import os
import unittest
from pathlib import Path

from django.db import connections

from docs.tools.api_pilot import configure_api_probe, create_probe_tables, observe_api_case, scenario
from docs.tools.pilot_postgres import temporary_postgres


def setUpModule():
    bin_dir = os.environ.get("REOPT_PILOT_PG_BIN")
    if not bin_dir:
        raise RuntimeError("Set REOPT_PILOT_PG_BIN to the PostgreSQL 18 binary directory")
    database, data = unittest.enterModuleContext(temporary_postgres(Path(bin_dir)))
    configure_api_probe(database)
    unittest.addModuleCleanup(connections.close_all)

    create_probe_tables(data)


class ApiPilotValidationTest(unittest.TestCase):
    def test_existing_tables_block_probe_initialization(self):
        with connections["default"].cursor() as cursor:
            cursor.execute("SHOW data_directory")
            directory, = cursor.fetchone()
        with self.assertRaisesRegex(RuntimeError, "existing public tables"):
            create_probe_tables(Path(directory).resolve())

    def probe(self, payload, expected_stage="accepted"):
        stage, result = observe_api_case(payload)
        self.assertEqual(stage, expected_stage, result)
        return result

    def test_pv_tilt_named_arrays_and_reserve_overrides(self):
        fixed = self.probe(scenario(PV={"array_type": 1, "operating_reserve_required_fraction": 0.1}))["PV"]
        self.assertEqual((fixed["tilt"], fixed["operating_reserve_required_fraction"]), (20, 0))
        arrays = self.probe(scenario(off_grid=True, PV=[
            {"name": "fixed", "array_type": 1},
            {"name": "tracking", "array_type": 2, "can_net_meter": True, "can_wholesale": True,
             "operating_reserve_required_fraction": 0.1},
        ]))["PV"]
        self.assertEqual([(pv["name"], pv["tilt"], pv["operating_reserve_required_fraction"]) for pv in arrays],
                         [("fixed", 20, 0.25), ("tracking", 0, 0.1)])
        self.assertFalse(arrays[1]["can_net_meter"])
        self.assertFalse(arrays[1]["can_wholesale"])
        errors = self.probe(scenario(PV=[{"name": "same"}, {"name": "same"}]), "clean_fields")
        self.assertIn("Duplicate PV name", errors["PV"])

    def test_storage_forwards_explicit_costs_but_not_omitted_costs(self):
        keys = ("installed_cost_per_kw", "installed_cost_per_kwh", "installed_cost_constant")
        omitted = self.probe(scenario(ElectricStorage={}))["ElectricStorage"]
        self.assertTrue(set(keys).isdisjoint(omitted))
        explicit = dict(zip(keys, (450.0, 300.0, 0.0), strict=True))
        validated = self.probe(scenario(ElectricStorage=explicit))["ElectricStorage"]
        self.assertEqual({key: validated[key] for key in keys}, explicit)
        errors = self.probe(scenario(ElectricStorage={"installed_cost_per_kw": -1}), "clean_fields")
        self.assertIn("installed_cost_per_kw", errors["ElectricStorage"])

    def test_generator_costs_replacement_and_field_missing_from_help(self):
        for off_grid, outage_only, cost, replacement_cost, replacement_year in (
            (False, True, 650, 0, 25), (False, False, 800, 0, 25), (True, False, 880, 880, 10),
        ):
            with self.subTest(off_grid=off_grid, outage_only=outage_only):
                result = self.probe(scenario(
                    off_grid=off_grid, Generator={"only_runs_during_grid_outage": outage_only},
                ))["Generator"]
                self.assertEqual((result["installed_cost_per_kw"], result["replace_cost_per_kw"],
                                  result["replacement_year"]), (cost, replacement_cost, replacement_year))
        explicit = self.probe(scenario(Generator={"installed_cost_per_kw": 0, "sells_energy_back_to_grid": True}))
        self.assertEqual(explicit["Generator"]["installed_cost_per_kw"], 0)
        self.assertIs(explicit["Generator"]["sells_energy_back_to_grid"], True)
        off_grid = self.probe(scenario(off_grid=True, Generator={"installed_cost_per_kw": 900}))["Generator"]
        self.assertEqual((off_grid["installed_cost_per_kw"], off_grid["replace_cost_per_kw"]), (900, 900))
        errors = self.probe(scenario(Generator={"installed_cost_per_kw": -1}), "clean_fields")
        self.assertIn("installed_cost_per_kw", errors["Generator"])

    def test_chp_single_and_dual_fuel_through_cross_clean(self):
        primary = {"fuel_cost_per_mmbtu": 7.0}
        single = self.probe(scenario(CHP=primary))["CHP"]
        self.assertNotIn("fuel2_type", single)
        dual = self.probe(scenario(CHP={**primary, "fuel2_cost_per_mmbtu": 9.0, "fuel2_switch_start_year": 5}))["CHP"]
        self.assertEqual((dual["fuel2_type"], dual["fuel2_cost_per_mmbtu"]), ("natural_gas", [9.0]))
        for extra, field in (
            ({"fuel2_type": "natural_gas", "fuel2_switch_start_year": 5}, "fuel2_cost_per_mmbtu"),
            ({"fuel2_cost_per_mmbtu": 9.0, "fuel2_switch_start_year": 5, "fuel_max_period": "month",
              "fuel_max_mmbtu_per_period": 100.0}, "fuel2_switch_start_year"),
        ):
            with self.subTest(field=field):
                errors = self.probe(scenario(CHP={**primary, **extra}), "clean")
                self.assertIn(field, errors["CHP"])

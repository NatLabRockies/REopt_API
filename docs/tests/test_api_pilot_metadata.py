import unittest

from django.core.exceptions import ValidationError
from docs.tools.api_pilot import configure_api_probe, read_metadata


PILOT_GROUPS = ("PV", "ElectricStorage", "Generator", "CHP")


def setUpModule():
    configure_api_probe({"ENGINE": "django.db.backends.dummy"})


class ApiPilotMetadataTest(unittest.TestCase):
    def test_pilot_view_metadata_matches_django_models(self):
        from reoptjl import models, views

        inputs = read_metadata(views.inputs)
        self.assertEqual(inputs, read_metadata(views.help))
        outputs = read_metadata(views.outputs)
        for suffix, document in (("Inputs", inputs), ("Outputs", outputs)):
            for group in PILOT_GROUPS:
                with self.subTest(group=group, suffix=suffix):
                    model = getattr(models, group + suffix)
                    advertised = document[group]
                    self.assertTrue(advertised)
                    self.assertEqual(advertised, model.info_dict(model))
                    fields = {field.attname for field in model._meta.fields}
                    public = advertised.keys() - {"possible_sets"}
                    self.assertTrue(public)
                    self.assertLessEqual(public, fields)
                    excluded = sorted(fields - public - {"id", "meta_id"})
                    if excluded:
                        print(f"{group}{suffix}: model fields absent from v3 metadata: {', '.join(excluded)}")

    def test_generator_declares_bounds_but_not_one_universal_cost(self):
        from reoptjl import views

        cost = read_metadata(views.inputs)["Generator"]["installed_cost_per_kw"]
        self.assertEqual(cost["min_value"], 0)
        self.assertEqual(cost["max_value"], 100_000)
        self.assertNotIn("default", cost)

    def test_chp_model_clean_distinguishes_single_and_dual_fuel(self):
        from reoptjl.models import CHPInputs

        base = {"fuel_cost_per_mmbtu": [7.0]}
        single = CHPInputs(**base)
        single.clean()
        self.assertIsNone(single.fuel2_type)

        dual = CHPInputs(**base, fuel2_cost_per_mmbtu=[9.0], fuel2_switch_start_year=5)
        dual.clean()
        self.assertEqual(dual.fuel2_type, "natural_gas")

        for extra, field in (
            ({"fuel2_type": "natural_gas", "fuel2_switch_start_year": 5}, "fuel2_cost_per_mmbtu"),
            ({"fuel2_cost_per_mmbtu": [9.0], "fuel2_switch_start_year": 5, "fuel_max_period": "month",
              "fuel_max_mmbtu_per_period": 100.0}, "fuel2_switch_start_year"),
        ):
            with self.subTest(field=field):
                with self.assertRaises(ValidationError) as error:
                    CHPInputs(**base, **extra).clean()
                self.assertIn(field, error.exception.message_dict)

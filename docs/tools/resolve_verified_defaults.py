from .generate_doc_tables import API_SOURCE, calculated, classified_default, load_json, same_value
from .inventory_inputs import BUILD, MAP
from .validate_contracts import validate_snapshot


GENERATOR = "Generator.installed_cost_per_kw"
WIND = "Wind.installed_cost_per_kw"
FINANCIAL = "Financial.offtaker_discount_rate_fraction"


def provenance(layer, file, symbol):
    return {"layer": layer, "file": file, "symbol": symbol}


SERIALIZER = provenance("api", "reoptjl/models.py", "get_input_dict_from_run_uuid")
WIND_CLEAN = provenance("api", "reoptjl/models.py", "WindInputs.clean")
WIND_TABLE = provenance("api", "reoptjl/models.py", "WIND_COST_DEFAULTS")
JULIA_WIND = provenance("julia", "src/core/wind.jl", "REopt.Wind")
JULIA_SECTOR = provenance("julia", "src/core/utils.jl", "REopt.get_sector_defaults")
SETTINGS_CLEAN = provenance("api", "reoptjl/models.py", "Settings.clean")
SITE_CLEAN = provenance("api", "reoptjl/models.py", "SiteInputs.clean")
FINANCIAL_CLEAN = provenance("api", "reoptjl/models.py", "FinancialInputs.clean")
EXISTING_BOILER_CLEAN = provenance("api", "reoptjl/models.py", "ExistingBoilerInputs.clean")
FUEL_DEFAULTS = provenance("api", "reoptjl/models.py", "FUEL_DEFAULTS")


def supported_rule(description, source, *probe_ids):
    return {"description": description, "source": source, "probe_ids": list(probe_ids)}


def observed(stage, probe, field):
    evidence = stage.get(probe)
    if not evidence or evidence["stage"] != "accepted" or field not in evidence["values"]:
        raise ValueError(f"{field}: missing accepted observation for {probe}")
    return evidence["values"][field]


def verify_omission(stage, probe, field):
    evidence = stage.get(probe)
    if not evidence or evidence["stage"] != "accepted" or field not in evidence["absent"] or field in evidence["values"]:
        raise ValueError(f"{field}: omission was not observed in {probe}")


def effective_api(default, *rules, explicit_values="preserved"):
    return {"default": default, "explicit_values": explicit_values, "rules": list(rules)}


def review_disagreement(evidence, decisions):
    matching = [decision for decision in decisions if same_value(decision["evidence"], evidence)]
    if not matching:
        return {**evidence, "status": "pending_review"}
    if len(matching) != 1 or matching[0]["decision"] != "document_both" or not matching[0]["reference"].strip():
        raise ValueError(f"{evidence['field']}: invalid runtime-disagreement review")
    return {**evidence, "status": "reviewed_document_both", "review_reference": matching[0]["reference"]}


def grid_default(field_id, handoff, source, grid_probe, off_grid_probe):
    flag = "Settings.off_grid_flag"
    return {
        "kind": "conditional",
        "source": source,
        "domains": {flag: [False, True]},
        "cases": [
            {"when": {flag: value}, "value": observed(handoff, probe, field_id), "probe_id": probe}
            for value, probe in ((False, grid_probe), (True, off_grid_probe))
        ],
    }


def settings_rules(fields, handoff):
    defaults = "settings-defaults-handoff"
    explicit = "settings-explicit-handoff"
    override = "settings-off-grid-override-handoff"
    rules = {}
    for name in ("timeout_seconds", "time_steps_per_hour", "optimality_tolerance", "add_soc_incentive",
                 "include_climate_in_objective", "include_health_in_objective", "off_grid_flag", "solver_name"):
        field_id = f"Settings.{name}"
        declaration = fields[field_id]["declaration"]
        if declaration["kind"] != "static" or not same_value(declaration["value"], observed(handoff, defaults, field_id)):
            raise ValueError(f"{field_id}: declared default differs from the worker payload")
        probe = override if name == "off_grid_flag" else explicit
        observed(handoff, probe, field_id)
        rules[field_id] = {"effective_api": effective_api(
            declaration, supported_rule("The worker payload retained the declared default on omission and the supplied "
                                        "value in the explicit case.", SERIALIZER, defaults, probe),
        )}

    field_id = "Settings.run_bau"
    verify_omission(handoff, "settings-null-bau-handoff", field_id)
    if not same_value(observed(handoff, override, field_id), False):
        raise ValueError("Off-grid validation no longer forces run_bau to false")
    rules[field_id] = {"effective_api": effective_api(
        grid_default(field_id, handoff, SETTINGS_CLEAN, defaults, "settings-off-grid-default-handoff"),
        supported_rule("Off-grid validation forces false even when true is submitted.", SETTINGS_CLEAN, override),
        supported_rule("On-grid, explicitly submitted false is preserved and null is omitted from the worker payload.",
                       SERIALIZER, explicit, "settings-null-bau-handoff"),
        explicit_values="conditional",
    )}
    return rules


def generator_operating_rules(handoff):
    grid, off_grid, explicit = (
        "generator-grid-defaults-handoff", "generator-off-grid-defaults-handoff", "generator-explicit-operating-handoff",
    )
    rules = {}
    for name in ("om_cost_per_kw", "min_turn_down_fraction", "replacement_year", "replace_cost_per_kw"):
        field_id = f"Generator.{name}"
        observed(handoff, explicit, field_id)
        if name == "replacement_year":
            default = calculated(["Settings.off_grid_flag", "Financial.analysis_years"])
            description = "When omitted, the grid-connected replacement year follows the analysis period; off-grid it is year 10."
        elif name == "replace_cost_per_kw":
            default = calculated(["Settings.off_grid_flag", GENERATOR])
            description = "When omitted, the grid-connected replacement cost is zero; off-grid it follows installed cost."
        else:
            default = grid_default(field_id, handoff, API_SOURCE, grid, off_grid)
            description = "When omitted, the default depends on grid connection."
        rules[field_id] = {"effective_api": effective_api(
            default,
            supported_rule(description, API_SOURCE, grid, off_grid),
            supported_rule("A supplied value was retained by the worker serializer.", SERIALIZER, explicit),
        )}
    return rules


def renewable_rules(fields, handoff):
    grid, off_grid = "renewables-grid-defaults", "renewables-off-grid-defaults"
    grid_explicit, off_grid_explicit = "renewables-grid-explicit", "renewables-off-grid-explicit"
    rules = {}
    for group in ("PV", "Wind"):
        for name in ("can_net_meter", "can_wholesale", "can_export_beyond_nem_limit", "operating_reserve_required_fraction"):
            field_id = f"{group}.{name}"
            for probe in (grid_explicit, off_grid_explicit):
                observed(handoff, probe, field_id)
            if name == "operating_reserve_required_fraction":
                description = "Grid-connected validation forces zero even when a value is supplied. Off-grid validation preserves a supplied fraction."
            else:
                description = "Off-grid validation forces false even when true is supplied. Grid-connected validation preserves a supplied flag."
            rules[field_id] = {"effective_api": effective_api(
                grid_default(field_id, handoff, API_SOURCE, grid, off_grid),
                supported_rule(description, API_SOURCE, grid_explicit, off_grid_explicit),
                explicit_values="conditional",
            )}

    for field_id in ("PV.array_type", "PV.can_curtail", "Wind.can_curtail"):
        declaration = fields[field_id]["declaration"]
        if declaration["kind"] != "static" or not same_value(declaration["value"], observed(handoff, grid, field_id)):
            raise ValueError(f"{field_id}: declared default differs from the worker payload")
        observed(handoff, grid_explicit, field_id)
        rules[field_id] = {"effective_api": effective_api(
            declaration, supported_rule("The worker payload retained the declared default on omission and the supplied "
                                        "value in the explicit case.", SERIALIZER, grid, grid_explicit),
        )}

    choices = {
        0: "pv-fixed-ground-south", 1: "pv-fixed-rooftop-equator", 2: "pv-one-axis-default-tilt",
        3: "pv-backtracking-default-tilt", 4: "pv-two-axis-default-tilt",
    }
    if set(fields["PV.array_type"]["choices"]) != choices.keys():
        raise ValueError("PV array types changed; expand the tilt probes before resolving")
    rules["PV.tilt"] = {"effective_api": effective_api(
        {"kind": "conditional", "source": API_SOURCE, "domains": {"PV.array_type": list(choices)},
         "cases": [
             {"when": {"PV.array_type": choice}, "value": observed(handoff, probe, "PV.tilt"), "probe_id": probe}
             for choice, probe in choices.items()
         ]},
        supported_rule("An explicit tilt survives worker serialization.", SERIALIZER, grid_explicit),
    )}
    for probe in ("pv-fixed-ground-south", "pv-fixed-rooftop-equator", grid_explicit):
        observed(handoff, probe, "PV.azimuth")
    rules["PV.azimuth"] = {"effective_api": effective_api(
        calculated(["Site.latitude"]),
        supported_rule("On omission, negative latitude uses zero degrees; zero and positive latitudes use 180 degrees.",
                       API_SOURCE, "pv-fixed-ground-south", "pv-fixed-rooftop-equator", grid),
        supported_rule("An explicit azimuth survives worker serialization.", SERIALIZER, grid_explicit),
    )}
    return rules


def storage_and_load_rules(fields, handoff):
    grid, off_grid = "storage-load-grid-defaults", "storage-load-off-grid-defaults"
    grid_explicit, off_grid_explicit = "storage-load-grid-explicit", "storage-load-off-grid-explicit"
    backup = "storage-backup-default-soc"
    rules = {}
    for name in ("soc_init_fraction", "can_grid_charge"):
        field_id = f"ElectricStorage.{name}"
        for probe in (grid_explicit, off_grid_explicit):
            observed(handoff, probe, field_id)
        rules[field_id] = {"effective_api": effective_api(
            grid_default(field_id, handoff, API_SOURCE, grid, off_grid),
            supported_rule("The API uses the grid-dependent default only when the field is omitted; explicit "
                           "values survived in both worker payloads.", SERIALIZER, grid_explicit, off_grid_explicit),
        )}

    field_id = "ElectricStorage.soc_min_fraction"
    for probe in (grid, backup, off_grid_explicit):
        observed(handoff, probe, field_id)
    rules[field_id] = {"effective_api": effective_api(
        calculated(["ElectricStorage.dispatch_strategy"]),
        supported_rule("On omission, backup dispatch uses 0.8; other dispatch strategies use 0.2.",
                       API_SOURCE, backup, grid, off_grid),
        supported_rule("An explicit minimum state of charge survives serialization.", SERIALIZER, off_grid_explicit),
    )}

    for field_id, explicit in (
        ("ElectricStorage.dispatch_strategy", backup),
        ("ElectricLoad.loads_kw_is_net", grid_explicit),
        ("ElectricLoad.critical_loads_kw_is_net", grid_explicit),
    ):
        declaration = fields[field_id]["declaration"]
        if declaration["kind"] != "static" or not same_value(declaration["value"], observed(handoff, grid, field_id)):
            raise ValueError(f"{field_id}: declared default differs from the worker payload")
        observed(handoff, explicit, field_id)
        rules[field_id] = {"effective_api": effective_api(
            declaration, supported_rule("The worker payload retained the declared default on omission and the supplied "
                                        "value in the explicit case.", SERIALIZER, grid, explicit),
        )}

    for name in ("installed_cost_per_kw", "installed_cost_per_kwh", "installed_cost_constant"):
        field_id = f"ElectricStorage.{name}"
        verify_omission(handoff, grid, field_id)
        observed(handoff, grid_explicit, field_id)
        rules[field_id] = {"effective_api": effective_api(
            {"kind": "none", "source": SERIALIZER},
            supported_rule("The worker omits an unset installed cost and preserves an explicitly supplied cost. "
                           "This is not a standalone Julia cost rule.", SERIALIZER, grid, grid_explicit),
        )}

    for name in ("critical_load_fraction", "operating_reserve_required_fraction", "min_load_met_annual_fraction"):
        field_id = f"ElectricLoad.{name}"
        for probe in (grid_explicit, off_grid_explicit):
            observed(handoff, probe, field_id)
        if name == "critical_load_fraction":
            description = "Off-grid validation forces 1, even when a value is supplied. Grid-connected validation preserves a supplied fraction."
        else:
            description = "Grid-connected validation forces the grid-connected value even when an input is supplied. Off-grid validation preserves a supplied fraction."
        rules[field_id] = {"effective_api": effective_api(
            grid_default(field_id, handoff, API_SOURCE, grid, off_grid),
            supported_rule(description, API_SOURCE, grid_explicit, off_grid_explicit),
            explicit_values="conditional",
        )}
    return rules


def site_and_financial_rules(fields, handoff):
    baseline, explicit = "site-financial-omitted", "site-financial-federal-explicit"
    rules = {}
    for field_id in (
        "Site.sector", "Site.include_grid_renewable_fraction_in_RE_constraints",
        "Site.include_exported_elec_emissions_in_total", "Site.include_exported_renewable_electricity_in_total",
        "Financial.analysis_years", "Financial.value_of_lost_load_per_kwh",
        "Financial.offgrid_other_capital_costs", "Financial.offgrid_other_annual_costs",
    ):
        declaration = fields[field_id]["declaration"]
        if declaration["kind"] != "static" or not same_value(declaration["value"], observed(handoff, baseline, field_id)):
            raise ValueError(f"{field_id}: declared default differs from the worker payload")
        probe = "financial-off-grid-costs" if field_id.startswith("Financial.offgrid_") else explicit
        observed(handoff, probe, field_id)
        rules[field_id] = {"effective_api": effective_api(
            declaration, supported_rule("The worker payload retained the declared default on omission and the supplied "
                                        "value in the explicit case.", SERIALIZER, baseline, probe),
        )}

    for name in ("federal_sector_state", "federal_procurement_type"):
        field_id = f"Site.{name}"
        required_probe = "site-federal-state-required" if name.endswith("_state") else "site-federal-procurement-required"
        rejection = handoff[required_probe]
        if rejection["stage"] != "clean" or rejection["values"] != {"rejected": "required inputs"}:
            raise ValueError(f"{field_id}: expected model-level federal input rejection")
        verify_omission(handoff, baseline, field_id)
        observed(handoff, explicit, field_id)
        rules[field_id] = {
            "omission": "conditional",
            "required_when": [{
                **supported_rule("Required for federal sites.", SITE_CLEAN, required_probe, explicit),
                "when": {"Site.sector": "federal"},
            }],
            "effective_api": effective_api(
                {"kind": "none", "source": SERIALIZER},
                supported_rule("When omission is allowed, an unset value is absent from the worker payload.",
                               SERIALIZER, baseline),
            ),
        }

    field_id = "Site.min_resil_time_steps"
    verify_omission(handoff, baseline, field_id)
    for probe in ("site-resilience-from-utility", "site-resilience-supplied", "site-resilience-explicit-zero"):
        observed(handoff, probe, field_id)
    rules[field_id] = {"effective_api": effective_api(
        calculated(["ElectricUtility.outage_start_time_steps", "ElectricUtility.outage_durations"]),
        supported_rule("When multiple outage starts and durations are supplied, omission or an explicit zero uses the "
                       "maximum duration; a nonzero supplied value survives.",
                       API_SOURCE, "site-resilience-from-utility", "site-resilience-explicit-zero", "site-resilience-supplied"),
        supported_rule("Without outage inputs, the omitted value was absent from the worker payload.", SERIALIZER, baseline),
        explicit_values="conditional",
    )}

    for name, dependency in (("owner_tax_rate_fraction", "offtaker_tax_rate_fraction"),
                             ("owner_discount_rate_fraction", "offtaker_discount_rate_fraction")):
        field_id = f"Financial.{name}"
        verify_omission(handoff, "financial-third-party-owner-rates-omitted", field_id)
        if not same_value(observed(handoff, "financial-single-owner-rates", field_id),
                          observed(handoff, "financial-single-owner-rates", f"Financial.{dependency}")):
            raise ValueError(f"{field_id}: single ownership no longer uses the offtaker rate")
        observed(handoff, explicit, field_id)
        rules[field_id] = {"effective_api": effective_api(
            calculated(["Financial.third_party_ownership", f"Financial.{dependency}"], FINANCIAL_CLEAN),
            supported_rule("Without third-party ownership, validation copies the offtaker rate over the owner value.",
                           FINANCIAL_CLEAN, "financial-single-owner-rates"),
            supported_rule("With third-party ownership, a supplied owner rate survives and an omitted rate stays absent.",
                           SERIALIZER, explicit, "financial-third-party-owner-rates-omitted"),
            explicit_values="conditional",
        )}

    field_id = "Financial.third_party_ownership"
    verify_omission(handoff, baseline, field_id)
    for probe in (explicit, "financial-single-owner-rates"):
        observed(handoff, probe, field_id)
    rules[field_id] = {"effective_api": effective_api(
        {"kind": "none", "source": SERIALIZER},
        supported_rule("Omitted ownership is left out of the worker payload; supplied true and false both survive.",
                       SERIALIZER, baseline, explicit, "financial-single-owner-rates"),
    )}
    field_id = "Financial.microgrid_upgrade_cost_fraction"
    declaration = fields[field_id]["declaration"]
    if declaration["kind"] != "static" or not same_value(declaration["value"], observed(handoff, baseline, field_id)):
        raise ValueError(f"{field_id}: declared default differs from the worker payload")
    for probe in ("financial-microgrid-null-grid", "financial-off-grid-costs", explicit):
        observed(handoff, probe, field_id)
    rules[field_id] = {"effective_api": effective_api(
        declaration,
        supported_rule("Unlike omission, explicit null is replaced by a grid-dependent value: 0.3 on-grid and 0 off-grid.",
                       API_SOURCE, "financial-microgrid-null-grid", "financial-off-grid-costs"),
        supported_rule("An explicit numeric fraction survives worker serialization.", SERIALIZER, explicit),
        explicit_values="conditional",
    )}
    return rules


def thermal_rules(fields, handoff):
    baseline, explicit = "thermal-declarations-omitted", "thermal-declarations-explicit"
    thermal_groups = {"ExistingBoiler", "Boiler", "ExistingChiller", "ElectricHeater"}
    expected = {field_id for field_id in fields if field_id.partition(".")[0] in thermal_groups}
    measured = handoff[baseline]["values"].keys() & handoff[explicit]["values"].keys()
    rules = {}
    for field_id in sorted(expected & measured):
        declaration = fields[field_id]["declaration"]
        if declaration["kind"] != "static" or declaration["value"] == []:
            continue
        if not same_value(declaration["value"], observed(handoff, baseline, field_id)):
            raise ValueError(f"{field_id}: declared default differs from the worker payload")
        observed(handoff, explicit, field_id)
        rules[field_id] = {"effective_api": effective_api(
            declaration, supported_rule("The worker payload retained the declared default on omission and the supplied "
                                        "value in the explicit case.", SERIALIZER, baseline, explicit),
        )}

    field_id = "ExistingBoiler.efficiency"
    production_type = "ExistingBoiler.production_type"
    heating_cases = {"hot_water": baseline, "steam": "existing-boiler-propane-defaults"}
    if set(fields[production_type]["choices"]) != heating_cases.keys():
        raise ValueError("Existing boiler production types changed; expand the efficiency probes")
    rules[field_id] = {"effective_api": effective_api(
        {"kind": "conditional", "source": API_SOURCE, "domains": {production_type: list(heating_cases)},
         "cases": [{"when": {production_type: name}, "value": observed(handoff, probe, field_id), "probe_id": probe}
                   for name, probe in heating_cases.items()]},
        supported_rule("A supplied efficiency survives worker serialization.", SERIALIZER, explicit),
    )}

    fuel_probes = {
        "natural_gas": baseline, "propane": "existing-boiler-propane-defaults",
        "landfill_bio_gas": "existing-boiler-landfill-defaults", "diesel_oil": "existing-boiler-diesel-defaults",
    }
    if set(fields["ExistingBoiler.fuel_type"]["choices"]) != fuel_probes.keys():
        raise ValueError("Existing boiler fuel choices changed; expand the fuel lookup probes")
    for name in ("fuel_renewable_energy_fraction", *(f"emissions_factor_lb_{pollutant}_per_mmbtu"
                                                      for pollutant in ("CO2", "NOx", "SO2", "PM25"))):
        field_id = f"ExistingBoiler.{name}"
        for probe in (*fuel_probes.values(), explicit):
            observed(handoff, probe, field_id)
        rules[field_id] = {"effective_api": effective_api(
            {"kind": "lookup", "source": EXISTING_BOILER_CLEAN, "reference": FUEL_DEFAULTS,
             "keys": ["ExistingBoiler.fuel_type"]},
            supported_rule("When omitted, the API reads the existing boiler fuel table for the selected fuel.",
                           EXISTING_BOILER_CLEAN, *fuel_probes.values()),
            supported_rule("A supplied value survives worker serialization, including explicit zero.",
                           SERIALIZER, explicit),
        )}

    for group, probe, stage, error, source in (
        ("ExistingBoiler", "existing-boiler-fuel-cost-required", "clean", "required inputs", EXISTING_BOILER_CLEAN),
        ("Boiler", "boiler-fuel-cost-required", "clean_fields", "fuel_cost_per_mmbtu",
         provenance("api", "reoptjl/models.py", "BoilerInputs.fuel_cost_per_mmbtu")),
    ):
        field_id = f"{group}.fuel_cost_per_mmbtu"
        rejection = handoff[probe]
        if rejection["stage"] != stage or rejection["values"] != {"rejected": error}:
            raise ValueError(f"{field_id}: expected missing fuel cost rejection during {stage}")
        for accepted in (baseline, explicit):
            observed(handoff, accepted, field_id)
        rules[field_id] = {
            "omission": "invalid",
            "effective_api": effective_api(
                {"kind": "required", "source": source},
                supported_rule("When the boiler input group is submitted, fuel cost is required.", source, probe),
                supported_rule("The worker sends a single price as a scalar and retains monthly prices as an array.",
                               SERIALIZER, baseline, explicit),
            ),
        }

    field_id = "ExistingChiller.cop"
    verify_omission(handoff, baseline, field_id)
    observed(handoff, explicit, field_id)
    rules[field_id] = {"effective_api": effective_api(
        {"kind": "none", "source": SERIALIZER},
        supported_rule("The worker omits an unset COP and retains an explicit value; this does not assign a Julia COP.",
                       SERIALIZER, baseline, explicit),
    )}
    if rules.keys() != expected:
        raise ValueError(f"Thermal rule coverage changed: {sorted(rules.keys() ^ expected)}")
    return rules


def passthrough_rules(fields, handoff, expected, baseline, explicit, *, extra=()):
    omitted = handoff[baseline]
    supplied = handoff[explicit]
    actual = set(omitted["values"]) | set(omitted["absent"])
    expected_probe_fields = expected | set(extra)
    if expected_probe_fields != actual or expected_probe_fields != supplied["values"].keys():
        raise ValueError(f"{baseline}: probes do not cover the selected field set: "
                         f"{sorted((expected_probe_fields ^ actual) | (expected_probe_fields ^ supplied['values'].keys()))}")
    rules = {}
    for field_id in sorted(expected):
        declaration = fields[field_id]["declaration"]
        observed(handoff, explicit, field_id)
        if declaration["kind"] == "static" and declaration["value"] in ("", []):
            verify_omission(handoff, baseline, field_id)
            default = {"kind": "none", "source": SERIALIZER}
            description = "The worker drops the empty declared value on omission and retains a supplied nonempty value."
        elif declaration["kind"] == "static":
            if not same_value(declaration["value"], observed(handoff, baseline, field_id)):
                raise ValueError(f"{field_id}: declared default differs from the worker payload")
            default = declaration
            description = "The worker payload retained the declared default on omission and the supplied value in the explicit case."
        elif declaration["kind"] == "none":
            verify_omission(handoff, baseline, field_id)
            default = {"kind": "none", "source": SERIALIZER}
            description = "The worker omits an unset field and retains a supplied value. This does not assign a Julia default."
        else:
            raise ValueError(f"{field_id}: declaration needs a separate runtime rule")
        rules[field_id] = {"effective_api": effective_api(
            default, supported_rule(description, SERIALIZER, baseline, explicit),
        )}
    return rules


def thermal_storage_and_turbine_rules(fields, handoff):
    groups = {"HotThermalStorage", "ColdThermalStorage", "HighTempThermalStorage", "SteamTurbine"}
    expected = {field_id for field_id in fields if field_id.partition(".")[0] in groups}
    return passthrough_rules(fields, handoff, expected, "thermal-storage-turbine-omitted", "thermal-storage-turbine-explicit")


def generation_rules(fields, handoff, previously_resolved):
    groups = {"Generator", "PV", "Wind"}
    not_in_batch = {
        "PV.name", "PV.production_factor_series", "Wind.pressure_atmospheres", "Wind.production_factor_series",
        "Wind.temperature_celsius", "Wind.wind_direction_degrees", "Wind.wind_meters_per_sec",
    }
    half, full = "Generator.electric_efficiency_half_load", "Generator.electric_efficiency_full_load"
    expected = {field_id for field_id in fields if field_id.partition(".")[0] in groups}
    expected -= previously_resolved.keys() | not_in_batch | {half}
    baseline, explicit, zero = (
        "generation-scalar-defaults", "generation-scalar-explicit", "generator-half-load-explicit-zero",
    )
    rules = passthrough_rules(fields, handoff, expected, baseline, explicit, extra=(half,))
    source = provenance("api", "reoptjl/models.py", "GeneratorInputs.clean")
    for probe in (baseline, zero):
        if not same_value(observed(handoff, probe, half), observed(handoff, probe, full)):
            raise ValueError(f"{half}: expected the full-load efficiency in {probe}")
    observed(handoff, explicit, half)
    rules[half] = {"effective_api": effective_api(
        calculated([full], source),
        supported_rule("An omitted half-load efficiency or explicit zero is replaced by the full-load efficiency.",
                       source, baseline, zero),
        supported_rule("An explicitly supplied nonzero half-load efficiency survives worker serialization.",
                       SERIALIZER, explicit),
        explicit_values="conditional",
    )}
    return rules


def chp_rules(fields, handoff):
    baseline, explicit = "chp-field-defaults", "chp-fields-explicit"
    separate = {
        "emissions_factor_lb_CO2_per_mmbtu", "emissions_factor_lb_NOx_per_mmbtu",
        "emissions_factor_lb_PM25_per_mmbtu", "emissions_factor_lb_SO2_per_mmbtu",
        "fuel2_cost_escalation_rate_fraction", "fuel2_cost_per_mmbtu", "fuel2_emissions_factor_lb_CO2_per_mmbtu",
        "fuel2_emissions_factor_lb_NOx_per_mmbtu", "fuel2_emissions_factor_lb_PM25_per_mmbtu",
        "fuel2_emissions_factor_lb_SO2_per_mmbtu", "fuel2_renewable_energy_fraction", "fuel2_switch_start_year",
        "fuel2_type", "fuel_cost_escalation_rate_fraction", "fuel_cost_per_mmbtu", "fuel_max_mmbtu_per_period",
        "fuel_max_period", "fuel_renewable_energy_fraction", "name", "operating_reserve_required_fraction",
        "production_factor_series", "unavailability_periods",
    }
    expected = {field_id for field_id in fields if field_id.startswith("CHP.")}
    expected -= {f"CHP.{name}" for name in separate}
    primary = "CHP.fuel_cost_per_mmbtu"
    rules = passthrough_rules(fields, handoff, expected, baseline, explicit, extra=(primary,))
    clean = provenance("api", "reoptjl/models.py", "CHPInputs.clean")
    primary_rejection = "chp-primary-fuel-cost-required"
    secondary_rejection = "chp-secondary-fuel-cost-required"
    for probe, error in ((primary_rejection, "required inputs"), (secondary_rejection, "fuel2_cost_per_mmbtu")):
        rejected = handoff[probe]
        if rejected["stage"] != "clean" or rejected["values"] != {"rejected": error}:
            raise ValueError(f"{probe}: expected model-level CHP fuel price rejection")
    rules[primary] = {
        "omission": "invalid",
        "effective_api": effective_api(
            {"kind": "required", "source": clean},
            supported_rule("Primary fuel cost is required for a submitted CHP group.", clean, primary_rejection),
            supported_rule("A single primary fuel price is serialized as a scalar and monthly prices are retained as an array.",
                           SERIALIZER, baseline, explicit),
        ),
    }

    secondary, fuel_type = "CHP.fuel2_cost_per_mmbtu", "CHP.fuel2_type"
    single, dual = "chp-monthly-handoff", "chp-scalar-handoff"
    dependencies = [
        secondary, "CHP.fuel2_cost_escalation_rate_fraction", "CHP.fuel2_switch_start_year",
        "CHP.fuel2_renewable_energy_fraction",
        *(f"CHP.fuel2_emissions_factor_lb_{pollutant}_per_mmbtu" for pollutant in ("CO2", "NOx", "SO2", "PM25")),
    ]
    for field_id in (secondary, fuel_type):
        verify_omission(handoff, single, field_id)
        observed(handoff, dual, field_id)
    rules[secondary] = {
        "omission": "conditional",
        "required_when": [{
            **supported_rule("A secondary fuel price is required when the inputs enable dual-fuel operation.",
                             clean, secondary_rejection, dual),
            "dependencies": [fuel_type, *(field for field in dependencies if field != secondary)],
        }],
        "effective_api": effective_api(
            {"kind": "none", "source": SERIALIZER},
            supported_rule("An omitted secondary price stays out of the single-fuel worker payload.", SERIALIZER, single),
        ),
    }
    rules[fuel_type] = {"effective_api": effective_api(
        calculated(dependencies, clean),
        supported_rule("Other secondary-fuel inputs cause an omitted fuel type to default to natural gas.",
                       clean, dual),
        supported_rule("A single-fuel payload omits the secondary fuel type.", SERIALIZER, single),
    )}

    reserve = "CHP.operating_reserve_required_fraction"
    grid, off_grid = "chp-reserve-grid-omitted", "chp-reserve-off-grid-omitted"
    rules[reserve] = {"effective_api": effective_api(
        grid_default(reserve, handoff, API_SOURCE, grid, off_grid),
        supported_rule("Grid-connected validation forces zero; off-grid validation retains a supplied reserve fraction.",
                       API_SOURCE, "chp-reserve-grid-explicit", "chp-reserve-off-grid-explicit"),
        explicit_values="conditional",
    )}
    rules.update(chp_fuel_and_handoff_rules(fields, handoff, clean))
    expected = {field_id for field_id in fields if field_id.startswith("CHP.")}
    if rules.keys() != expected:
        raise ValueError(f"CHP rule coverage changed: {sorted(rules.keys() ^ expected)}")
    return rules


def chp_fuel_and_handoff_rules(fields, handoff, clean):
    baseline, custom, renewable = "chp-remaining-omitted", "chp-custom-fuels-explicit", "chp-renewable-fractions-explicit"
    fuels = ("natural_gas", "landfill_bio_gas", "propane", "diesel_oil")
    fuel_probes = tuple(f"chp-standard-fuel-{fuel}" for fuel in fuels)
    rules = {}
    for secondary in (False, True):
        prefix = "fuel2" if secondary else "fuel"
        fuel_type = f"CHP.{prefix}_type"
        if set(fields[fuel_type]["choices"]) != {*fuels, "custom"}:
            raise ValueError(f"{fuel_type}: fuel choices changed; expand the CHP lookup probes")
        rejection = "chp-custom-secondary-requires-factors" if secondary else "chp-custom-primary-requires-factors"
        error = handoff[rejection]
        if error["stage"] != "clean" or error["values"] != {"rejected": f"{prefix}_type"}:
            raise ValueError(f"{fuel_type}: expected missing custom-fuel inputs to be rejected")
        required = [{
            **supported_rule("Required when the corresponding fuel type is custom.", clean, rejection, custom),
            "when": {fuel_type: "custom"},
        }]
        emission_prefix = "fuel2_emissions_factor" if secondary else "emissions_factor"
        for field_id in (f"CHP.{prefix}_renewable_energy_fraction",
                         *(f"CHP.{emission_prefix}_lb_{pollutant}_per_mmbtu"
                           for pollutant in ("CO2", "NOx", "PM25", "SO2"))):
            for probe in (*fuel_probes, custom):
                observed(handoff, probe, field_id)
            notes = [supported_rule("On omission with a standard fuel, validation uses the fuel lookup.",
                                    clean, *fuel_probes)]
            if secondary:
                verify_omission(handoff, baseline, field_id)
                notes.append(supported_rule("No secondary-fuel value is sent in the single-fuel case.",
                                            SERIALIZER, baseline))
            if "renewable" in field_id:
                if not same_value(observed(handoff, custom, field_id), 0):
                    raise ValueError(f"{field_id}: custom-fuel renewable fraction default changed")
                observed(handoff, renewable, field_id)
                notes.append(supported_rule("Custom fuel defaults to zero renewable fraction; a supplied fraction survives.",
                                            clean, custom, renewable))
                rule = {}
            else:
                rule = {"omission": "conditional", "required_when": required}
                notes.append(supported_rule("For a custom fuel, the supplied emission factor is retained, including zero.",
                                            SERIALIZER, custom))
            rules[field_id] = {**rule, "effective_api": effective_api(
                {"kind": "lookup", "source": clean, "reference": FUEL_DEFAULTS, "keys": [fuel_type]}, *notes,
            )}

        escalation = f"CHP.{prefix}_cost_escalation_rate_fraction"
        verify_omission(handoff, baseline, escalation)
        observed(handoff, custom, escalation)
        rules[escalation] = {
            "omission": "conditional", "required_when": required,
            "effective_api": effective_api(
                {"kind": "none", "source": SERIALIZER},
                supported_rule("When omission is allowed, an unset escalation rate stays out of the worker payload.",
                               SERIALIZER, baseline),
                supported_rule("A supplied rate is retained.", SERIALIZER, custom),
            ),
        }

    switches = "chp-fuel-switch-existing-capacity", "chp-secondary-fuel-switch-conflict"
    for probe, error in (
        *((probe, "fuel2_switch_start_year") for probe in switches),
        ("chp-fuel-cap-missing-period", "fuel_max_period"), ("chp-fuel-cap-missing-amount", "fuel_max_period"),
        ("chp-series-invalid-length", "production_factor_series"),
    ):
        rejection = handoff[probe]
        stage = "cross_clean" if probe == "chp-series-invalid-length" else "clean"
        if rejection["stage"] != stage or rejection["values"] != {"rejected": error}:
            raise ValueError(f"{probe}: expected CHP {error} rejection during {stage}")

    field_id = "CHP.fuel2_switch_start_year"
    verify_omission(handoff, baseline, field_id)
    observed(handoff, custom, field_id)
    rules[field_id] = {"effective_api": effective_api(
        {"kind": "none", "source": SERIALIZER},
        supported_rule("The switch year is omitted when unset and forwarded when allowed and supplied.",
                       SERIALIZER, baseline, custom),
        supported_rule("The API rejects a fuel switch combined with a fuel cap or existing CHP capacity.",
                       clean, *switches),
    )}
    cap, period = "CHP.fuel_max_mmbtu_per_period", "CHP.fuel_max_period"
    for field_id, other, rejection in ((cap, period, "chp-fuel-cap-missing-amount"),
                                       (period, cap, "chp-fuel-cap-missing-period")):
        verify_omission(handoff, baseline, field_id)
        for probe in ("chp-fuel-cap-pair", "chp-dual-fuel-cap-pair"):
            observed(handoff, probe, field_id)
        rules[field_id] = {
            "omission": "conditional",
            "required_when": [{
                **supported_rule("Required when the other fuel cap field is supplied.", clean, rejection, "chp-fuel-cap-pair"),
                "dependencies": [other],
            }],
            "effective_api": effective_api(
                {"kind": "none", "source": SERIALIZER},
                supported_rule("An omitted cap pair is absent; the worker retains a valid pair for single or dual fuel.",
                               SERIALIZER, baseline, "chp-fuel-cap-pair", "chp-dual-fuel-cap-pair"),
            ),
        }

    field_id = "CHP.name"
    declaration = fields[field_id]["declaration"]
    if declaration["kind"] != "static" or not same_value(declaration["value"], observed(handoff, baseline, field_id)):
        raise ValueError("CHP.name: single-object declaration differs from the worker payload")
    observed(handoff, "chp-unnamed-array-member", field_id)
    observed(handoff, "chp-explicit-name-and-maintenance", field_id)
    verify_omission(handoff, "chp-explicit-empty-single-name", field_id)
    rules[field_id] = {"effective_api": effective_api(
        declaration,
        supported_rule("An unnamed array entry gets a positional name; a single object uses the declared name on omission.",
                       provenance("api", "reoptjl/validators.py", "InputValidator.__init__"), baseline, "chp-unnamed-array-member"),
        supported_rule("The worker retains a supplied name but drops an explicit empty name on a single object.",
                       SERIALIZER, "chp-explicit-name-and-maintenance", "chp-explicit-empty-single-name"),
        explicit_values="conditional",
    )}
    field_id = "CHP.unavailability_periods"
    verify_omission(handoff, baseline, field_id)
    observed(handoff, "chp-explicit-name-and-maintenance", field_id)
    rules[field_id] = {"effective_api": effective_api(
        {"kind": "none", "source": SERIALIZER},
        supported_rule("The worker omits unset maintenance periods and preserves a supplied array of entries.",
                       SERIALIZER, baseline, "chp-explicit-name-and-maintenance"),
    )}
    field_id = "CHP.production_factor_series"
    verify_omission(handoff, baseline, field_id)
    observed(handoff, "chp-series-resampled", field_id)
    rules[field_id] = {"effective_api": effective_api(
        {"kind": "none", "source": SERIALIZER},
        supported_rule("The worker omits an unset production series.", SERIALIZER, baseline),
        supported_rule("The validator resamples a valid series to match the job resolution and rejects unsupported lengths.",
                       provenance("api", "reoptjl/validators.py", "validate_time_series"),
                       "chp-series-resampled", "chp-series-invalid-length"),
        explicit_values="conditional",
    )}
    return rules


def heat_technology_rules(fields, handoff):
    baseline, explicit = "heat-tech-omitted", "heat-tech-explicit"
    groups = {"GHP", "CST", "AbsorptionChiller"}
    separate = {"GHP.ghpghx_inputs", "GHP.ghpghx_response_uuids", "GHP.ghpghx_responses"}
    area, lifetime = "GHP.building_sqft", "GHP.ghx_useful_life_years"
    expected = {field_id for field_id in fields if field_id.partition(".")[0] in groups}
    expected -= separate | {area, lifetime}
    rules = passthrough_rules(fields, handoff, expected, baseline, explicit, extra=(area, lifetime))

    missing, zero = "ghp-building-area-missing", "ghp-building-area-zero"
    for probe, stage, error in ((missing, "clean_fields", "building_sqft"), (zero, "clean", "required inputs")):
        rejected = handoff[probe]
        if rejected["stage"] != stage or rejected["values"] != {"rejected": error}:
            raise ValueError(f"{probe}: expected invalid building area to be rejected in {stage}")
    observe_area = provenance("api", "reoptjl/models.py", "GHPInputs.clean")
    for probe in (baseline, explicit):
        observed(handoff, probe, area)
    rules[area] = {"effective_api": effective_api(
        {"kind": "required", "source": observe_area},
        supported_rule("A submitted GHP group requires a nonzero building area.", observe_area, missing, zero),
        supported_rule("A valid area is retained in the worker payload.", SERIALIZER, baseline, explicit),
    )}

    longer, shorter = "ghp-lifetime-omitted-longer-analysis", "ghp-lifetime-explicit-shorter-analysis"
    if not same_value(fields[lifetime]["declaration"]["value"], observed(handoff, baseline, lifetime)):
        raise ValueError("GHP useful life differs from its declaration in the short-analysis probe")
    for probe in (explicit, longer, shorter):
        observed(handoff, probe, lifetime)
    rules[lifetime] = {"effective_api": effective_api(
        calculated(["Financial.analysis_years"]),
        supported_rule("The API starts with the declared useful life on omission, then raises it to the analysis period "
                       "if the analysis period is longer.", API_SOURCE, baseline, longer),
        supported_rule("An explicit useful life is extended only when it is shorter than the analysis period.",
                       API_SOURCE, explicit, shorter),
        explicit_values="conditional",
    )}
    return rules


def storage_financial_remaining_rules(fields, handoff, previously_resolved):
    baseline, explicit = "storage-financial-omitted", "storage-financial-explicit"
    series = "ElectricStorage.fixed_soc_series_fraction"
    expected = {field_id for field_id in fields if field_id.partition(".")[0] in {"ElectricStorage", "Financial"}}
    expected -= previously_resolved.keys() | {series}
    rules = passthrough_rules(fields, handoff, expected, baseline, explicit, extra=(series,))
    verify_omission(handoff, baseline, series)
    observed(handoff, explicit, series)
    resampled = "storage-fixed-soc-resampled"
    observed(handoff, resampled, series)
    invalid = "storage-fixed-soc-invalid-length"
    rejected = handoff[invalid]
    if rejected["stage"] != "cross_clean" or rejected["values"] != {"rejected": "fixed_soc_series_fraction"}:
        raise ValueError(f"{series}: expected invalid series length rejection")
    rules[series] = {"effective_api": effective_api(
        {"kind": "none", "source": SERIALIZER},
        supported_rule("An omitted series stays out of the worker payload; a supplied one-element array passed "
                       "through unexpanded in the API probe.", SERIALIZER, baseline, explicit),
        supported_rule("For longer inputs, validation resamples a valid series to match the job resolution and "
                       "rejects unsupported lengths.", provenance("api", "reoptjl/validators.py", "validate_time_series"), resampled, invalid),
        explicit_values="conditional",
    )}
    return rules


def utility_tariff_rules(fields, handoff):
    baseline, explicit = "utility-tariff-defaults", "utility-tariff-explicit"
    utility, tariff = "ElectricUtility", "ElectricTariff"
    separate = {
        utility: {
            "cambium_levelization_years", "outage_durations", "outage_probabilities", "outage_start_time_steps",
            "outage_start_time_step", "outage_end_time_step",
            *(f"emissions_factor_{name}_decrease_fraction" for name in ("CO2", "NOx", "PM25", "SO2")),
            *(f"emissions_factor_series_lb_{name}_per_kwh" for name in ("CO2", "NOx", "PM25", "SO2")),
        },
        tariff: {
            "urdb_label", "urdb_response", "urdb_rate_name", "urdb_utility_name", "blended_annual_energy_rate",
            "blended_annual_demand_rate", "monthly_demand_rates", "monthly_energy_rates",
            "export_rate_beyond_net_metering_limit", "wholesale_rate", "tou_energy_rates_per_kwh",
            "coincident_peak_load_active_time_steps", "coincident_peak_load_charge_per_kw",
        },
    }
    expected = {field_id for field_id in fields if field_id.partition(".")[0] in separate}
    expected -= {f"{group}.{name}" for group, names in separate.items() for name in names}
    selected = {
        probe: {**handoff[probe], "values": {key: value for key, value in handoff[probe]["values"].items() if key in expected},
                "absent": [key for key in handoff[probe]["absent"] if key in expected]}
        for probe in (baseline, explicit)
    }
    rules = passthrough_rules(fields, selected, expected, baseline, explicit)
    utility_clean = provenance("api", "reoptjl/models.py", "ElectricUtilityInputs.clean")
    tariff_clean = provenance("api", "reoptjl/models.py", "ElectricTariffInputs.clean")
    resample = provenance("api", "reoptjl/validators.py", "validate_time_series")

    def reject(probe, field):
        if handoff[probe]["stage"] != "clean" or handoff[probe]["values"] != {"rejected": field}:
            raise ValueError(f"{probe}: expected model-level rejection for {field}")

    def no_worker_value(field_id, omission_probe, value_probe, *notes, explicit_values="preserved", **constraints):
        verify_omission(handoff, omission_probe, field_id)
        observed(handoff, value_probe, field_id)
        rules[field_id] = {**constraints, "effective_api": effective_api(
            {"kind": "none", "source": SERIALIZER},
            supported_rule("An unset field is omitted in the tested worker payload; a supplied value is serialized.",
                           SERIALIZER, omission_probe, value_probe),
            *notes, explicit_values=explicit_values,
        )}

    uniform, outage = "utility-outage-uniform", "utility-outage-explicit"
    for name in ("outage_start_time_steps", "outage_durations"):
        no_worker_value(f"{utility}.{name}", baseline, outage)
    for name, other, probe in (
        ("outage_start_time_step", "outage_end_time_step", "utility-deterministic-requires-outage-start"),
        ("outage_end_time_step", "outage_start_time_step", "utility-deterministic-requires-outage-end"),
    ):
        reject(probe, name)
        no_worker_value(f"{utility}.{name}", baseline, "utility-deterministic-outage",
                        omission="conditional", required_when=[{
                            **supported_rule("Required when the other deterministic outage endpoint is supplied.",
                                             utility_clean, probe, "utility-deterministic-outage"),
                            "dependencies": [f"{utility}.{other}"],
                        }])

    probabilities = f"{utility}.outage_probabilities"
    verify_omission(handoff, baseline, probabilities)
    for probe in (uniform, outage):
        observed(handoff, probe, probabilities)
    reject("utility-outage-probabilities-sum", "outage_probabilities")
    reject("utility-outage-probabilities-require-durations", "missing required inputs")
    rules[probabilities] = {"effective_api": effective_api(
        calculated([f"{utility}.outage_durations"], utility_clean),
        supported_rule("Omitted probabilities become uniform when durations are supplied; without durations the "
                       "worker omits them.", utility_clean, baseline, uniform),
        supported_rule("Supplied probabilities require durations and must sum to one.", utility_clean, outage,
                       "utility-outage-probabilities-sum", "utility-outage-probabilities-require-durations"),
    )}
    level = f"{utility}.cambium_levelization_years"
    verify_omission(handoff, baseline, level)
    for probe in (uniform, outage):
        observed(handoff, probe, level)
    rules[level] = {"effective_api": effective_api(
        calculated([f"{utility}.outage_start_time_steps", "Financial.analysis_years"]),
        supported_rule("With outage start timesteps, an omitted levelization period follows the analysis years. "
                       "An explicit period is retained; the no-outage fixture omits an unset period.",
                       API_SOURCE, baseline, uniform, outage),
    )}

    decrease = "EMISSIONS_DECREASE_DEFAULTS"
    for name in ("CO2", "NOx", "PM25", "SO2"):
        series = f"{utility}.emissions_factor_series_lb_{name}_per_kwh"
        observed(handoff, "utility-emissions-resampled", series)
        no_worker_value(series, baseline, explicit,
                        supported_rule("A supplied hourly series is resampled to the job resolution.",
                                       resample, "utility-emissions-resampled"), explicit_values="conditional")
        field_id = f"{utility}.emissions_factor_{name}_decrease_fraction"
        observed(handoff, explicit, field_id)
        if name == "CO2":
            verify_omission(handoff, baseline, field_id)
            for probe in ("utility-co2-avert-default", "utility-co2-series-default"):
                observed(handoff, probe, field_id)
            default = calculated([f"{utility}.co2_from_avert", series], utility_clean)
            note = supported_rule(f"AVERT or a supplied CO2 series uses the {decrease} fallback for an omitted rate; "
                                  "the default fixture leaves it unset.", utility_clean, baseline,
                                  "utility-co2-avert-default", "utility-co2-series-default")
        else:
            default = {"kind": "static", "source": utility_clean, "value": observed(handoff, baseline, field_id)}
            note = supported_rule(f"Validation fills an omitted rate from {decrease}.", utility_clean, baseline)
        rules[field_id] = {"effective_api": effective_api(
            default, note, supported_rule("The worker retains a supplied rate.", SERIALIZER, explicit),
        )}

    monthly, missing = "tariff-alternative-monthly", "tariff-missing-complete-alternative"
    reject(missing, "required inputs")
    for name in ("blended_annual_energy_rate", "blended_annual_demand_rate", "monthly_energy_rates", "monthly_demand_rates"):
        blended = name.startswith("blended")
        no_worker_value(f"{tariff}.{name}", monthly if blended else baseline, baseline if blended else monthly,
                        supported_rule("This pair is one of several ways to supply a complete tariff input set.",
                                       tariff_clean, baseline, monthly, missing))
    for name in ("wholesale_rate", "export_rate_beyond_net_metering_limit", "tou_energy_rates_per_kwh"):
        field_id = f"{tariff}.{name}"
        hourly = "tariff-tou-and-export-hourly"
        observed(handoff, hourly, field_id)
        export = name != "tou_energy_rates_per_kwh"
        if export:
            if not isinstance(observed(handoff, explicit, field_id), (int, float)):
                raise ValueError(f"{field_id}: expected a scalar at the worker boundary")
        no_worker_value(field_id, baseline, explicit if export else hourly,
                        supported_rule("Validation resamples hourly values to the job resolution.", resample, hourly),
                        *([supported_rule("The worker serializes a single export rate as a scalar.", SERIALIZER, explicit)]
                          if export else []),
                        explicit_values="conditional")
    reject("tariff-coincident-peak-mismatch", "coincident peak")
    for name in ("coincident_peak_load_active_time_steps", "coincident_peak_load_charge_per_kw"):
        no_worker_value(f"{tariff}.{name}", baseline, explicit,
                        supported_rule("Each coincident peak charge must have a matching set of timesteps.",
                                       tariff_clean, explicit, "tariff-coincident-peak-mismatch"))
    return rules


def ashp_site_rules(fields, handoff, previously_resolved):
    baseline, explicit = "ashp-site-defaults", "ashp-site-explicit"
    heat_pumps = {"ASHPSpaceHeater": "space", "ASHPWaterHeater": "water"}
    expected = {field_id for field_id in fields if field_id.partition(".")[0] in {*heat_pumps, "Site"}}
    expected -= previously_resolved.keys()
    coordinates = {"Site.latitude", "Site.longitude"}
    minimums = {f"{group}.{name}" for group in heat_pumps for name in (
        "min_allowable_ton", "min_allowable_peak_capacity_fraction",
    )}

    def selected_observation(probe):
        source = handoff[probe]
        return {**source, "values": {key: value for key, value in source["values"].items() if key not in minimums},
                "absent": [key for key in source["absent"] if key not in minimums]}

    rules = passthrough_rules(fields, {probe: selected_observation(probe) for probe in (baseline, explicit)},
                              expected - coordinates - minimums, baseline, explicit, extra=coordinates)

    def reject(probe, stage, field):
        evidence = handoff[probe]
        if evidence["stage"] != stage or evidence["values"] != {"rejected": field}:
            raise ValueError(f"{probe}: expected {field} rejection during {stage}")

    for field_id in sorted(coordinates):
        name = field_id.partition(".")[2]
        probe = f"site-{name}-required"
        reject(probe, "clean_fields", name)
        observed(handoff, explicit, field_id)
        source = fields[field_id]["source"]
        rules[field_id] = {"effective_api": effective_api(
            {"kind": "required", "source": source},
            supported_rule("The API requires this coordinate and the worker retains the supplied value.",
                           source, probe, explicit),
        )}

    alternate = "ashp-alternate-minimum"
    for group, slug in heat_pumps.items():
        ton = f"{group}.min_allowable_ton"
        fraction = f"{group}.min_allowable_peak_capacity_fraction"
        source = provenance("api", "reoptjl/models.py", f"{group}Inputs.clean")
        conflict = f"ashp-{slug}-both-minimums"
        reject(conflict, "clean", "bad inputs")
        ton_probe, fraction_probe = (alternate, explicit) if slug == "space" else (explicit, alternate)
        verify_omission(handoff, baseline, ton)
        verify_omission(handoff, ton_probe, fraction)
        verify_omission(handoff, fraction_probe, ton)
        observed(handoff, ton_probe, ton)
        observed(handoff, fraction_probe, fraction)
        if not same_value(observed(handoff, baseline, fraction), 0.25):
            raise ValueError(f"{fraction}: the default on omission changed")
        rules[ton] = {"effective_api": effective_api(
            {"kind": "none", "source": SERIALIZER},
            supported_rule("An absolute minimum is optional, but cannot be supplied together with a fraction.",
                           source, baseline, ton_probe, conflict),
        )}
        rules[fraction] = {"effective_api": effective_api(
            calculated([ton], source),
            supported_rule("When both minimums are omitted, validation sets the fraction to 0.25. With an absolute "
                           "minimum the worker omits the fraction.", source, baseline, ton_probe),
            supported_rule("The API rejects supplying both minimums and retains an explicitly supplied fraction by itself.",
                           source, conflict, fraction_probe),
        )}
        curve_kinds = ("heating", "cooling") if slug == "space" else ("heating",)
        for kind in curve_kinds:
            bad_curve = f"ashp-{slug}-{kind}-length-mismatch"
            reject(bad_curve, "clean", "mismatched length")
            for suffix in ("cf_reference", "cop_reference", "reference_temps_degF"):
                field_id = f"{group}.{kind}_{suffix}"
                rules[field_id]["effective_api"]["rules"].append(supported_rule(
                    "The reference temperature, COP, and capacity-factor arrays must have matching lengths.",
                    source, explicit, bad_curve,
                ))
    return rules


def load_profile_rules(fields, handoff, previously_resolved):
    baseline = "load-reference-explicit"
    blend = "load-blended-reference-explicit"
    direct = "load-direct-time-series-resampled"
    direct_defaults = "load-direct-default-year-and-fractions"
    scaling = "load-reference-scaling"
    alternatives = "load-process-blend-and-cooling-fractions"
    groups = {"ElectricLoad", "CoolingLoad", "SpaceHeatingLoad", "DomesticHotWaterLoad", "ProcessHeatLoad"}
    reference_fields = ("doe_reference_name", "blended_doe_reference_names", "blended_doe_reference_percents")
    thermal_groups = ("CoolingLoad", "SpaceHeatingLoad", "DomesticHotWaterLoad")
    inherited = {f"{group}.{name}" for group in thermal_groups for name in reference_fields}
    expected = {field_id for field_id in fields if field_id.partition(".")[0] in groups}
    expected -= previously_resolved.keys() | inherited
    scaling_fields = handoff[scaling]["values"].keys() & expected
    alternatives_fields = handoff[alternatives]["values"].keys() & expected
    direct_fields = handoff[direct]["values"].keys() & expected
    rules = {}
    resample = provenance("api", "reoptjl/validators.py", "validate_time_series")

    def reject(probe, field):
        evidence = handoff[probe]
        if evidence["stage"] != "clean" or evidence["values"] != {"rejected": field}:
            raise ValueError(f"{probe}: expected model-level rejection for {field}")

    reject("load-electric-no-valid-alternative", "required inputs")
    reject("load-electric-invalid-blend", "blended_doe_reference_percents")
    reject("load-cooling-invalid-monthly-fractions", "monthly_fractions_of_electric_load")
    scaling_flags = {f"{group}.normalize_and_scale_load_profile_input" for group in groups - {"CoolingLoad"}}
    for field_id in sorted(scaling_flags):
        declaration = fields[field_id]["declaration"]
        if declaration["kind"] != "static" or not same_value(declaration["value"], observed(handoff, baseline, field_id)):
            raise ValueError(f"{field_id}: declaration differs from the serialized default")
        observed(handoff, scaling, field_id)
        rules[field_id] = {"effective_api": effective_api(
            declaration, supported_rule("The worker sends the declared default on omission and the supplied "
                                        "normalization flag in the explicit case.", SERIALIZER, baseline, scaling),
        )}

    year = "ElectricLoad.year"
    verify_omission(handoff, direct_defaults, year)
    observed(handoff, direct, year)
    if not all(same_value(observed(handoff, probe, year), 2017) for probe in (baseline, blend)):
        raise ValueError("The electric-load reference year no longer matches the verified case")
    electric_clean = provenance("api", "reoptjl/models.py", "ElectricLoadInputs.clean")
    rules[year] = {"effective_api": effective_api(
        calculated(["ElectricLoad.doe_reference_name", "ElectricLoad.blended_doe_reference_names"], electric_clean),
        supported_rule("A single or blended DOE reference profile sets year to 2017, overriding a supplied year.",
                       electric_clean, baseline, blend),
        supported_rule("With a supplied time series, the worker preserves a supplied year and omits an unset year.",
                       SERIALIZER, direct_defaults, direct),
        explicit_values="conditional",
    )}

    resampled = {
        "ElectricLoad.loads_kw", "ElectricLoad.critical_loads_kw", "CoolingLoad.thermal_loads_ton",
        "CoolingLoad.per_time_step_fractions_of_electric_load",
        *(f"{group}.fuel_loads_mmbtu_per_hour" for group in ("SpaceHeatingLoad", "DomesticHotWaterLoad", "ProcessHeatLoad")),
    }
    for field_id in sorted(expected - rules.keys()):
        if field_id == "ElectricLoad.doe_reference_name":
            omitted_probe, supplied_probe = blend, baseline
        elif field_id.startswith("ElectricLoad.blended_doe_reference_"):
            omitted_probe, supplied_probe = baseline, blend
        elif field_id.endswith(".addressable_load_fraction"):
            omitted_probe, supplied_probe = direct_defaults, direct
        else:
            omitted_probe = baseline
            supplied_probe = (scaling if field_id in scaling_fields else alternatives if field_id in alternatives_fields
                              else direct if field_id in direct_fields else None)
            if supplied_probe is None:
                raise ValueError(f"{field_id}: no explicit load input probe")
        verify_omission(handoff, omitted_probe, field_id)
        observed(handoff, supplied_probe, field_id)
        notes = [supported_rule("In the tested scenario with this field unset, the worker omitted it.",
                                SERIALIZER, omitted_probe)]
        if field_id in resampled:
            notes.append(supported_rule("The API resampled the supplied hourly values to the job resolution.",
                                        resample, supplied_probe))
        else:
            notes.append(supported_rule("The worker retained the supplied input in the explicit case.",
                                        SERIALIZER, supplied_probe))
        if field_id.startswith("ElectricLoad.blended_doe_reference_"):
            notes.append(supported_rule("When a blend is used without a single reference, the fractions must sum to one.",
                                        electric_clean, blend, "load-electric-invalid-blend"))
        if field_id == "CoolingLoad.monthly_fractions_of_electric_load":
            notes.append(supported_rule("A supplied monthly fraction array must contain 12 values.",
                                        provenance("api", "reoptjl/models.py", "CoolingLoadInputs.clean"),
                                        alternatives, "load-cooling-invalid-monthly-fractions"))
        rules[field_id] = {"effective_api": effective_api(
            {"kind": "none", "source": SERIALIZER}, *notes,
            explicit_values="conditional" if field_id in resampled else "preserved",
        )}
    for group, single, rejected in (
        ("CoolingLoad", "load-cooling-inherits-electric-reference", "load-cooling-no-electric-reference"),
        ("SpaceHeatingLoad", "load-heating-inherits-electric-reference", "load-heating-no-electric-reference"),
        ("DomesticHotWaterLoad", "load-heating-inherits-electric-reference", "load-dhw-no-electric-reference"),
    ):
        rejection = handoff[rejected]
        if rejection["stage"] != "cross_clean" or rejection["values"] != {"rejected": "doe_reference_name"}:
            raise ValueError(f"{group}: expected a validation error when no load or reference can be used")
        for name in reference_fields:
            field_id = f"{group}.{name}"
            if field_id not in fields:
                raise ValueError(f"{field_id}: inherited field is missing from the API declarations")
            named = name == "doe_reference_name"
            fallback_probe = single if named else "load-thermal-inherits-electric-blend"
            explicit_probe = baseline if named else blend
            verify_omission(handoff, direct, field_id)
            observed(handoff, fallback_probe, field_id)
            observed(handoff, explicit_probe, field_id)
            if group == "CoolingLoad":
                for probe in ("load-cooling-annual-fraction-without-reference", "load-cooling-monthly-fraction-without-reference"):
                    verify_omission(handoff, probe, field_id)
            rules[field_id] = {"effective_api": effective_api(
                calculated([f"ElectricLoad.{name}"]),
                supported_rule("When no direct load or local reference is supplied, validation inherits the matching "
                               "electric-load reference input. Without a usable source it rejects the request.",
                               API_SOURCE, fallback_probe, rejected),
                supported_rule("A supplied local reference is preserved. A direct load does not need a reference.",
                               SERIALIZER, explicit_probe, direct),
            )}
    return rules


def reference_edge_rules(fields, handoff):
    baseline = "meta-and-renewables-omitted"
    src = "reoptjl/validators.py"
    rules = {}
    for field_id in ("Meta.address", "Meta.description"):
        verify_omission(handoff, baseline, field_id)
        verify_omission(handoff, "meta-not-forwarded", "Meta")
        rules[field_id] = {"effective_api": effective_api(
            {"kind": "none", "source": SERIALIZER},
            supported_rule("This user metadata does not appear in the model payload, even when supplied.",
                           SERIALIZER, baseline, "meta-not-forwarded"),
            explicit_values="overridden",
        )}

    field_id = "PV.name"
    declaration = fields[field_id]["declaration"]
    if declaration["kind"] != "static" or not same_value(declaration["value"], observed(handoff, baseline, field_id)):
        raise ValueError(f"{field_id}: declared name differs from the worker payload")
    verify_omission(handoff, "pv-empty-name", field_id)
    observed(handoff, "pv-explicit-name", field_id)
    for name in ("PV.0.name", "PV.1.name"):
        observed(handoff, "pv-named-array-members", name)
    rules[field_id] = {"effective_api": effective_api(
        declaration,
        supported_rule("The worker sends the declared name for an unnamed single object, preserves submitted names, "
                       "and omits an explicitly empty name.", SERIALIZER, baseline, "pv-explicit-name",
                       "pv-named-array-members", "pv-empty-name"),
        explicit_values="conditional",
    )}

    for probe, field in (("pv-invalid-production-length", "production_factor_series"),
                         ("wind-invalid-resource-length", "wind_meters_per_sec")):
        rejected = handoff[probe]
        if rejected["stage"] != "cross_clean" or rejected["values"] != {"rejected": field}:
            raise ValueError(f"{probe}: expected invalid series length rejection")
    for field_id in ("PV.production_factor_series", "Wind.production_factor_series", "Wind.pressure_atmospheres",
                     "Wind.temperature_celsius", "Wind.wind_direction_degrees", "Wind.wind_meters_per_sec"):
        verify_omission(handoff, baseline, field_id)
        observed(handoff, "renewable-worker-series-resampled", field_id)
        rules[field_id] = {"effective_api": effective_api(
            {"kind": "none", "source": SERIALIZER},
            supported_rule("The worker omits an unset series.", SERIALIZER, baseline),
            supported_rule("With positive maximum capacity, validation resamples supplied hourly data to the job resolution.",
                           provenance("api", src, "validate_time_series"), "renewable-worker-series-resampled"),
            explicit_values="conditional",
        )}

    for probe, field in (("tariff-worker-urdb-name-incomplete", "required inputs"),
                         ("tariff-worker-urdb-invalid-response", "urdb_response")):
        rejected = handoff[probe]
        if rejected["stage"] != "clean" or rejected["values"] != {"rejected": field}:
            raise ValueError(f"{probe}: expected an invalid URDB fixture rejection")
    for name, probe, note in (
        ("urdb_label", "tariff-worker-urdb-label", "The API retains an accepted URDB label; this did not test a live lookup."),
        ("urdb_utility_name", "tariff-worker-urdb-name-pair", "A utility and rate name can form a complete tariff input set."),
        ("urdb_rate_name", "tariff-worker-urdb-name-pair", "A rate name alone was rejected when no other tariff inputs were provided."),
        ("urdb_response", "tariff-worker-urdb-response", "The API validates an inline URDB response before serializing it."),
    ):
        field_id = f"ElectricTariff.{name}"
        verify_omission(handoff, baseline, field_id)
        observed(handoff, probe, field_id)
        rejections = {"urdb_rate_name": ("tariff-worker-urdb-name-incomplete",),
                      "urdb_response": ("tariff-worker-urdb-invalid-response",)}
        rules[field_id] = {"effective_api": effective_api(
            {"kind": "none", "source": SERIALIZER},
            supported_rule("An unset field is omitted from the worker payload.", SERIALIZER, baseline),
            supported_rule(note, provenance("api", "reoptjl/models.py", "ElectricTariffInputs.clean"),
                           probe, *rejections.get(name, ())),
        )}
    return rules


def ghp_exchanger_rules(handoff):
    baseline, inline, invalid = "ghp-exchanger-inputs-omitted", "ghp-exchanger-inline-inputs", "ghp-exchanger-invalid-nested-input"
    inline_response, stored = "ghp-exchanger-inline-response", "ghp-exchanger-response-from-database"
    inputs, responses, response_ids = "GHP.ghpghx_inputs", "GHP.ghpghx_responses", "GHP.ghpghx_response_uuids"
    nested = provenance("api", "reoptjl/validators.py", "validate_nested_ghpghx_inputs")
    ghp_clean = provenance("api", "reoptjl/models.py", "GHPInputs.clean")
    for field in (inputs, responses, response_ids):
        verify_omission(handoff, baseline, field)
    observed(handoff, inline, inputs)
    observed(handoff, inline_response, responses)
    verify_omission(handoff, stored, response_ids)
    for field in ("ghp_uuid", "inputs.borehole_depth_ft", "outputs.number_of_boreholes"):
        observed(handoff, stored, f"{responses}.0.{field}")
    rejected = handoff[invalid]
    if rejected["stage"] != "cross_clean" or rejected["values"] != {"rejected": "ghpghx_inputs"}:
        raise ValueError(f"{inputs}: expected an invalid nested exchanger input rejection")
    return {
        inputs: {"effective_api": effective_api(
            {"kind": "none", "source": SERIALIZER},
            supported_rule("The worker omits unset exchanger inputs and preserves validated inline inputs.",
                           SERIALIZER, baseline, inline),
            supported_rule("The API field-validates nested inputs when no response UUIDs are supplied.",
                           nested, inline, invalid),
        )},
        response_ids: {"effective_api": effective_api(
            {"kind": "none", "source": SERIALIZER},
            supported_rule("Supplied response UUIDs trigger a database lookup, then are removed from the worker payload.",
                           ghp_clean, stored),
            explicit_values="overridden",
        )},
        responses: {"effective_api": effective_api(
            calculated([response_ids], ghp_clean),
            supported_rule("The worker forwards inline responses without a UUID lookup, and omits the field if neither "
                           "inline responses nor UUIDs are supplied.", SERIALIZER, inline_response, baseline),
            supported_rule("If UUIDs are supplied, stored responses replace supplied inline responses.",
                           ghp_clean, stored),
            explicit_values="conditional",
        )},
    }


def assemble(api_schema, pin, api, julia, handoff):
    fields = {field["id"]: field for group in api_schema["groups"].values() for field in group["fields"]}

    generator = classified_default(fields[GENERATOR], api)
    if not same_value(observed(handoff, "generator-explicit-handoff", GENERATOR), 0):
        raise ValueError("Generator explicit-zero evidence changed")
    generator["rules"].append(supported_rule("An explicit zero survives worker serialization.", SERIALIZER,
                                             "generator-explicit-handoff"))

    wind_probes = {
        "residential": "wind-residential-lookup", "commercial": "wind-class-lookup",
        "medium": "wind-medium-lookup", "large": "wind-large-lookup",
    }
    if set(fields["Wind.size_class"]["choices"]) != {*wind_probes, ""}:
        raise ValueError("Wind class choices changed; update the lookup evidence before resolving")
    differences = []
    decisions = load_json(MAP.parent / "runtime_disagreement_reviews.json")
    for size, probe in wind_probes.items():
        api_value = observed(api, probe, WIND)
        julia_probe = f"wind-julia-{size}"
        julia_value = observed(julia, julia_probe, "installed_cost_per_kw")
        if not same_value(api_value, julia_value):
            differences.append(review_disagreement({
                "field": WIND, "size_class": size, "unit": "USD/kW",
                "api": api_value, "standalone_julia": julia_value,
                "api_probe": probe, "julia_probe": julia_probe, "reopt_jl": pin,
            }, decisions))
    verify_omission(handoff, "wind-omitted-handoff", WIND)
    verify_omission(api, "wind-class-empty", WIND)
    if not same_value(observed(api, "wind-class-lookup", WIND),
                      observed(handoff, "wind-commercial-handoff", WIND)):
        raise ValueError("Commercial Wind cost changed at the API handoff boundary")
    if not same_value(observed(api, "wind-explicit-zero", WIND), 0):
        raise ValueError("Wind explicit-zero evidence changed")
    wind = effective_api(
        {"kind": "lookup", "source": WIND_CLEAN, "reference": WIND_TABLE, "keys": ["Wind.size_class"]},
        supported_rule("With a supplied size class and an omitted cost, the API uses its class lookup.",
                       WIND_CLEAN, *wind_probes.values()),
        supported_rule("When both class and cost are omitted, the worker sends no installed cost.",
                       SERIALIZER, "wind-omitted-handoff"),
        supported_rule("An explicitly empty size class does not trigger the API cost lookup.",
                       WIND_CLEAN, "wind-class-empty"),
        supported_rule("An explicit zero bypasses the API lookup.", WIND_CLEAN, "wind-explicit-zero"),
    )

    verify_omission(handoff, "financial-omitted-handoff", FINANCIAL)
    if not same_value(observed(handoff, "financial-explicit-handoff", FINANCIAL),
                      observed(api, "financial-discount-explicit", FINANCIAL)):
        raise ValueError("Explicit Financial discount rate changed at the API handoff boundary")
    financial = effective_api(
        {"kind": "none", "source": SERIALIZER},
        supported_rule("The worker leaves an omitted rate out of the Julia payload, and preserves a supplied rate.",
                       SERIALIZER, "financial-omitted-handoff", "financial-explicit-handoff"),
    )
    runtime_rules = {
        GENERATOR: {"effective_api": generator},
        WIND: {"effective_api": wind,
               "standalone_julia": calculated(["Wind.size_class", "Wind.average_elec_load"], JULIA_WIND)},
        FINANCIAL: {"effective_api": financial, "standalone_julia": calculated(
            ["Site.sector", "Site.federal_procurement_type", "Site.federal_sector_state"], JULIA_SECTOR)},
        **settings_rules(fields, handoff),
        **generator_operating_rules(handoff),
        **renewable_rules(fields, handoff),
        **storage_and_load_rules(fields, handoff),
        **site_and_financial_rules(fields, handoff),
        **thermal_rules(fields, handoff),
        **thermal_storage_and_turbine_rules(fields, handoff),
        **chp_rules(fields, handoff),
        **heat_technology_rules(fields, handoff),
        **utility_tariff_rules(fields, handoff),
    }
    runtime_rules.update(generation_rules(fields, handoff, runtime_rules))
    runtime_rules.update(storage_financial_remaining_rules(fields, handoff, runtime_rules))
    runtime_rules.update(ashp_site_rules(fields, handoff, runtime_rules))
    runtime_rules.update(load_profile_rules(fields, handoff, runtime_rules))
    runtime_rules.update(reference_edge_rules(fields, handoff))
    runtime_rules.update(ghp_exchanger_rules(handoff))
    groups = {}
    for field_id, rules in sorted(runtime_rules.items()):
        group = groups.setdefault(field_id.partition(".")[0], {
            "fields": [], "constraints": {"possible_sets": [], "rules": []},
        })
        group["fields"].append({**fields[field_id], **rules})
    resolved = {"schema_version": 1, "api_major": 3, "scope": "partial", "reopt_jl": pin, "groups": groups}
    validate_snapshot("resolved_inputs.json", resolved)
    return resolved, differences


def coverage(api_schema, resolved):
    validate_snapshot("reopt_api_inputs.json", api_schema)
    validate_snapshot("resolved_inputs.json", resolved)
    if api_schema["scope"] != "full":
        raise ValueError("Resolution coverage requires a full API declaration export")
    api_ids = {row["id"] for group in api_schema["groups"].values() for row in group["fields"]}
    resolved_ids = {row["id"] for group in resolved["groups"].values() for row in group["fields"]}
    if extra := resolved_ids - api_ids:
        raise ValueError(f"Resolved schema includes fields not in the API declaration export: {sorted(extra)}")
    missing = {}
    for field in sorted(api_ids - resolved_ids):
        missing.setdefault(field.partition(".")[0], []).append(field)
    return {"declared_count": len(api_ids), "resolved_count": len(resolved_ids),
            "missing_count": len(api_ids - resolved_ids), "unresolved": missing}


def require_complete(report, scope):
    if report["missing_count"]:
        raise ValueError(f"Full resolution is not ready: {report['missing_count']} of {report['declared_count']} inputs are unresolved")
    if any(entry.get("status") != "reviewed_document_both" or not entry.get("review_reference", "").strip()
           for entry in report["disagreements"]):
        raise ValueError("Full resolution still has runtime disagreements awaiting review")
    if scope != "full":
        raise ValueError("The schema is scoped as partial despite complete API input-rule coverage")


def main():
    root = BUILD / "api-reference-live"
    report = load_json(root / "resolution" / "coverage.json")
    resolved = load_json(root / "resolution" / "resolved_inputs.partial.json")
    actual = coverage(load_json(root / "evidence" / "reopt_api_inputs.json"), resolved)
    if any(report.get(key) != value for key, value in actual.items()):
        raise SystemExit("Resolution coverage report does not match the live draft")
    print(f"{actual['resolved_count']} of {actual['declared_count']} API input rules resolved in the live draft.")
    try:
        require_complete(report, resolved["scope"])
    except ValueError as error:
        raise SystemExit(f"{error}. See docs/build/api-reference-live/resolution/coverage.json.") from error


if __name__ == "__main__":
    main()

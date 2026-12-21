include(joinpath(@__DIR__, "verify_julia_pin.jl"))

const DOCS_DIR = normpath(joinpath(@__DIR__, ".."))
length(ARGS) == 4 && ARGS[1] == "--scope" && ARGS[2] in ("pilot", "partial", "full") && ARGS[3] == "--out" ||
    error("Usage: export_reopt_jl_schema.jl --scope pilot|partial|full --out EMPTY_DIRECTORY")
output = ARGS[4]
isdir(output) && isempty(readdir(output)) || error("--out must be an existing empty staging directory")
pin = verify_julia_pin(joinpath(DOCS_DIR, "..", "julia_src"))

import JSON
import REopt

Base.PkgId(REopt).uuid == pin.uuid && pkgversion(REopt) == pin.version && realpath(pkgdir(REopt)) == pin.source ||
    error("The loaded REopt package does not match the verified pin")

function observe(case)
    topic = case["topic"]
    keywords = (Symbol(key) => value for (key, value) in case["inputs"])
    values = if topic == "PV"
        cost, _, size_class = REopt.get_pv_cost_params(; keywords...)
        Dict("installed_cost_per_kw" => cost, "size_class" => size_class)
    elseif topic == "ElectricStorage"
        power, energy, _, size_class = REopt.get_electric_storage_cost_params(; keywords...)
        Dict("installed_cost_per_kw" => power, "installed_cost_per_kwh" => energy, "size_class" => size_class)
    elseif topic == "Generator"
        generator = REopt.Generator(; keywords...)
        Dict(string(name) => getproperty(generator, name)
             for name in (:installed_cost_per_kw, :replace_cost_per_kw, :replacement_year))
    elseif topic == "CHP"
        chp = REopt.get_chp_defaults_prime_mover_size_class(; keywords...)
        Dict(name => chp[name] for name in ("prime_mover", "size_class"))
    else
        error("Unknown Julia pilot topic $topic")
    end
    return Dict("id" => case["id"], "stage" => "accepted", "values" => values, "absent" => [])
end

function origin(file, symbol)
    return Dict("layer" => "julia", "file" => "src/core/" * file, "symbol" => "REopt." * symbol)
end

function calculated(file, symbol, dependencies)
    source = origin(file, symbol)
    return Dict("kind" => "calculated", "source" => source, "implementation" => source, "dependencies" => dependencies)
end

if ARGS[2] in ("partial", "full")
    include(joinpath(@__DIR__, "export_julia_constructor_defaults.jl"))
    for (name, payload) in constructor_snapshot(ARGS[2])
        open(joinpath(output, name), "w") do io
            JSON.print(io, payload, 2)
            println(io)
        end
    end
    exit()
end

function pilot_field(group, input_struct, name, shape, description, unit, default)
    declared = get(shape, "type", String[])
    return Dict(
        "id" => "$group.$name", "native_type" => string(fieldtype(input_struct, Symbol(name))),
        "shape" => shape, "description" => description, "source" => default["source"],
        "units" => isnothing(unit) ? Dict("status" => "unitless") : Dict("status" => "known", "label" => unit),
        "accepts_null" => declared == "null" || (declared isa AbstractVector && "null" in declared),
        "omission" => "allowed", "required_when" => [], "bounds" => Dict(), "choices" => [],
        "standalone_julia" => default,
    )
end

fixture = JSON.parsefile(joinpath(DOCS_DIR, "data", "pilot", "julia.json"))
observations = observe.(fixture)
by_id = Dict(case["id"] => case["values"] for case in observations)
generator_cost = Dict(
    "kind" => "conditional", "source" => origin("generator.jl", "Generator"),
    "domains" => Dict("Settings.off_grid_flag" => [false, true], "Generator.only_runs_during_grid_outage" => [false, true]),
    "cases" => [
        Dict("when" => Dict("Settings.off_grid_flag" => true), "probe_id" => "julia-generator-off-grid",
             "value" => by_id["julia-generator-off-grid"]["installed_cost_per_kw"]),
        Dict("when" => Dict("Settings.off_grid_flag" => false, "Generator.only_runs_during_grid_outage" => true),
             "probe_id" => "julia-generator-grid-outage", "value" => by_id["julia-generator-grid-outage"]["installed_cost_per_kw"]),
        Dict("when" => Dict("Settings.off_grid_flag" => false, "Generator.only_runs_during_grid_outage" => false),
             "probe_id" => "julia-generator-grid-continuous", "value" => by_id["julia-generator-grid-continuous"]["installed_cost_per_kw"]),
    ],
)

storage(file, name, unit) = pilot_field("ElectricStorage", REopt.ElectricStorageDefaults, name,
    Dict("type" => ["number", "null"]), "Size-class-dependent installed battery cost.", unit,
    calculated(file, "get_electric_storage_cost_params", ["ElectricStorage.size_class", "ElectricLoad.electric_load_annual_peak", "ElectricLoad.electric_load_average"]))
fields = Dict(
    "PV" => [pilot_field("PV", REopt.PV, "installed_cost_per_kw",
        Dict("anyOf" => [Dict("type" => "number"), Dict("type" => "array", "items" => Dict("type" => "number"))]),
        "Size-class and mounting-dependent installed PV cost.", "USD/kW",
        calculated("pv.jl", "get_pv_cost_params", ["PV.size_class", "PV.array_type", "ElectricLoad.electric_load_annual_kwh"]))],
    "ElectricStorage" => [storage("energy_storage/electric_storage.jl", "installed_cost_per_kw", "USD/kW"),
                          storage("energy_storage/electric_storage.jl", "installed_cost_per_kwh", "USD/kWh")],
    "Generator" => [pilot_field("Generator", REopt.Generator, "installed_cost_per_kw", Dict("type" => "number"),
                                "Installed diesel generator cost.", "USD/kW", generator_cost)],
    "CHP" => [pilot_field("CHP", REopt.CHP, "prime_mover", Dict("type" => ["string", "null"]),
        "Prime mover selected by the CHP defaults helper.", nothing,
        calculated("chp.jl", "get_chp_defaults_prime_mover_size_class",
                   ["CHP.hot_water_or_steam", "CHP.avg_boiler_fuel_load_mmbtu_per_hour", "CHP.avg_electric_load_kw"]))],
)
groups = Dict(name => Dict("fields" => rows, "constraints" => Dict("possible_sets" => [], "rules" => []))
              for (name, rows) in fields)
snapshot = Dict("schema_version" => 1, "api_major" => 3, "scope" => "pilot",
                "reopt_jl" => Dict("version" => string(pin.version), "tree_hash" => pin.tree_hash), "groups" => groups)
for (name, payload) in (("reopt_jl_schema.json", snapshot), ("julia_pilot_evidence.json", observations))
    open(joinpath(output, name), "w") do io
        JSON.print(io, payload, 2)
        println(io)
    end
end

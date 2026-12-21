include(joinpath(@__DIR__, "verify_julia_pin.jl"))

const DOCS_DIR = normpath(joinpath(@__DIR__, ".."))
length(ARGS) == 1 || error("Usage: inventory_julia_inputs.jl EMPTY_OUTPUT_DIRECTORY")
output = only(ARGS)
isdir(output) && isempty(readdir(output)) || error("Expected an existing empty staging directory")
pin = verify_julia_pin(joinpath(DOCS_DIR, "..", "julia_src"))

import JSON
import REopt

Base.PkgId(REopt).uuid == pin.uuid && pkgversion(REopt) == pin.version && realpath(pkgdir(REopt)) == pin.source ||
    error("The loaded REopt package does not match the verified pin")

function package_method(method)
    method.module === REopt || return nothing
    file = string(method.file)
    location = isabspath(file) ? file : joinpath(pin.source, file)
    isfile(location) || error("Cannot locate source for REopt method $(method.name)")
    relative = replace(relpath(realpath(location), pin.source), '\\' => '/')
    (relative == ".." || startswith(relative, "../")) && error("REopt method source is outside the pinned package")
    keywords = string.(Base.kwarg_decl(method))
    return Dict("file" => relative, "line" => method.line, "keywords" => sort!(unique(keywords)))
end

function inspect_topic(group, mapping)
    mapping["status"] == "api_only" && return Dict("status" => "api_only", "reason" => mapping["reason"])
    symbol = mapping["symbol"]
    constructor = getproperty(REopt, Symbol(symbol))
    methods_in_package = filter(!isnothing, package_method.(collect(methods(constructor))))
    isempty(methods_in_package) && error("No pinned constructor methods found for $group ($symbol)")
    storage = get(mapping, "storage_type", symbol)
    type = getproperty(REopt, Symbol(storage))
    isstructtype(type) || error("Mapped storage type $storage is not a struct")
    fields = Dict(string(name) => string(fieldtype(type, name)) for name in fieldnames(type))
    return Dict("status" => mapping["status"], "symbol" => "REopt.$symbol",
                "storage_type" => "REopt.$storage", "fields" => fields,
                "methods" => sort!(unique(methods_in_package); by=row -> (row["file"], row["line"], join(row["keywords"], ","))))
end

function observe(case)
    kwargs = (Symbol(key) => value for (key, value) in case["inputs"])
    values = if case["topic"] == "Wind"
        wind = REopt.Wind(; kwargs...)
        Dict("installed_cost_per_kw" => wind.installed_cost_per_kw, "size_class" => wind.size_class)
    elseif case["topic"] == "Financial"
        financial = REopt.get_sector_defaults(; struct_name="Financial", kwargs...)
        Dict("offtaker_discount_rate_fraction" => financial["offtaker_discount_rate_fraction"])
    else
        error("Unknown Julia mapping probe topic $(case["topic"])")
    end
    return Dict("id" => case["id"], "stage" => "accepted", "values" => values, "absent" => [])
end

mapping = JSON.parsefile(joinpath(DOCS_DIR, "data", "julia_topics.json"))
fixture = JSON.parsefile(joinpath(DOCS_DIR, "data", "julia_mapping_probes.json"))
result = Dict("reopt_jl" => Dict("version" => string(pin.version), "tree_hash" => pin.tree_hash),
              "julia_version" => string(VERSION),
              "groups" => Dict(group => inspect_topic(group, entry) for (group, entry) in mapping),
              "observations" => observe.(fixture))
open(joinpath(output, "julia_input_evidence.json"), "w") do io
    JSON.print(io, result, 2)
    println(io)
end

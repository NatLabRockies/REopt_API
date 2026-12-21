import GhpGhx

function property_shape(type, values)
    members = type === Any ? unique(typeof.(values)) : Base.uniontypes(type)
    alternatives = map(members) do member
        member === Nothing && return "null"
        member <: Bool && return "boolean"
        member <: Integer && return "integer"
        member <: Real && return "number"
        member <: AbstractString && return "string"
        member <: AbstractVector{<:Real} && return "array"
        error("Unsupported constructor probe field type: $member")
    end
    alternatives = sort!(unique(alternatives))
    "number" in alternatives && filter!(!=("integer"), alternatives)
    shape = Dict{String, Any}("type" => (length(alternatives) == 1 ? only(alternatives) : alternatives))
    if "array" in alternatives
        arrays = filter(member -> member <: AbstractVector, members)
        shape["items"] = Dict("type" => all(member -> member <: AbstractVector{<:Integer}, arrays) ? "integer" : "number")
    end
    return shape
end

function hourly_fixture_series(pattern)
    n = length(pattern)
    n > 0 && 8760 % n == 0 || error("Storage fixture patterns must divide evenly into 8760 hours")
    return repeat(Float64.(pattern), 8760 ÷ n)
end

function storage_observation(constructor, case, kwargs)
    context = get(case, "context", Dict())
    allowed = Set(["sector", "federal_procurement_type", "off_grid", "load_pattern", "financial"])
    issubset(keys(context), allowed) || error("Unknown storage fixture context in $(case["id"])")
    latitude, longitude = 39.74, -104.99
    sector = get(context, "sector", "commercial/industrial")
    procurement = get(context, "federal_procurement_type", "")
    state = sector == "federal" ? "CO" : ""
    off_grid = get(context, "off_grid", false)
    site = REopt.Site(; latitude, longitude, sector, federal_procurement_type=procurement, federal_sector_state=state)
    financial_inputs = get(context, "financial", Dict())
    issubset(keys(financial_inputs), ("offtaker_discount_rate_fraction", "offtaker_tax_rate_fraction")) ||
        error("Unknown financial storage fixture context in $(case["id"])")
    financial = REopt.Financial(; latitude, longitude, sector, federal_procurement_type=procurement,
                                federal_sector_state=state, off_grid_flag=off_grid,
                                (Symbol(key) => value for (key, value) in financial_inputs)...)
    inputs = Dict{Symbol, Any}(kwargs)
    if constructor === REopt.ElectricStorage
        loads = hourly_fixture_series(get(context, "load_pattern", [15, 35]))
        load = REopt.ElectricLoad(; latitude, longitude, loads_kw=loads, year=2017, off_grid_flag=off_grid)
        # Scenario supplies these derived inputs before invoking ElectricStorage.
        inputs[:off_grid_flag] = off_grid
        inputs[:electric_load_annual_peak] = maximum(load.loads_kw)
        inputs[:electric_load_average] = sum(load.loads_kw) / length(loads)
        return constructor(inputs, financial, site, load, REopt.PV[], 1, 0)
    end
    return constructor(inputs, financial, site, 1)
end

function fixture_boiler(context)
    return haskey(context, "boiler_production_type") ?
        REopt.ExistingBoiler(; production_type=context["boiler_production_type"], fuel_cost_per_mmbtu=5.0) : nothing
end

function thermal_context_observation(constructor, case, kwargs)
    context = get(case, "context", Dict())
    inputs = Dict{String, Any}(string(key) => value for (key, value) in kwargs)
    if constructor === REopt.SteamTurbine
        allowed = ("average_boiler_fuel_load", "sector", "federal_procurement_type")
        issubset(keys(context), allowed) || error("Unknown steam turbine fixture context in $(case["id"])")
        fuel_load = get(context, "average_boiler_fuel_load", nothing)
        return constructor(inputs;
            avg_boiler_fuel_load_mmbtu_per_hour=isnothing(fuel_load) ? nothing : Float64(fuel_load),
            sector=get(context, "sector", "commercial/industrial"),
            federal_procurement_type=get(context, "federal_procurement_type", ""))
    elseif constructor === REopt.AbsorptionChiller
        allowed = ("cooling_peak_ton", "boiler_production_type", "chp_prime_mover")
        issubset(keys(context), allowed) || error("Unknown absorption chiller fixture context in $(case["id"])")
        cooling_load = REopt.CoolingLoad(; year=2017, thermal_loads_ton=fill(Float64(context["cooling_peak_ton"]), 8760))
        existing_boiler = fixture_boiler(context)
        return constructor(inputs; cooling_load, existing_boiler, chp_prime_mover=get(context, "chp_prime_mover", nothing))
    end
    error("No thermal context adapter for $constructor")
end

function constructor_fixture_input(value)
    if value isa Dict
        if length(value) == 2 && haskey(value, "repeat") && haskey(value, "count")
            return repeat(constructor_fixture_input(value["repeat"]), value["count"])
        end
        return Dict(key => constructor_fixture_input(item) for (key, item) in value)
    elseif value isa Vector
        !isempty(value) && all(item -> item isa Int, value) && return Int.(value)
        all(item -> item isa Real && !(item isa Bool), value) && return Float64.(value)
        return map(constructor_fixture_input, value)
    end
    return value
end

const CONSTRUCTOR_HTTP_FIXTURE = Ref{Union{Nothing, Vector}}(nothing)
const CONSTRUCTOR_HTTP_FAILURE = Ref(false)

function unexpected_constructor_request(message)
    CONSTRUCTOR_HTTP_FAILURE[] = true
    error(message)
end

function REopt.HTTP.get(url::String; query=nothing, kwargs...)
    pending = CONSTRUCTOR_HTTP_FIXTURE[]
    (isnothing(pending) || isempty(pending)) && unexpected_constructor_request("Unexpected HTTP GET in offline constructor probes")
    request = first(pending)
    endpoint = first(split(url, '?'; limit=2))
    endpoint == request["url"] || unexpected_constructor_request("Unexpected constructor probe HTTP endpoint")
    params = if isnothing(query)
        try
            REopt.HTTP.URIs.queryparams(REopt.HTTP.URI(url))
        catch error
            error isa ArgumentError || rethrow()
            unexpected_constructor_request("Invalid URI in offline constructor probe")
        end
    else
        query
    end
    for (name, value) in request["query"]
        get(params, name, nothing) == value || unexpected_constructor_request("Unexpected constructor probe HTTP parameter $name")
    end
    popfirst!(pending)
    return REopt.HTTP.Response(200, JSON.json(constructor_fixture_input(request["response"])))
end

function observe_constructor(constructor, case, adapter)
    kwargs = Dict(Symbol(key) => constructor_fixture_input(value) for (key, value) in case["inputs"])
    if constructor === REopt.ElectricLoad && get(kwargs, :critical_loads_kw, nothing) isa AbstractVector
        # The standalone keyword requires Vector{Real}, not Vector{Float64}.
        kwargs[:critical_loads_kw] = Vector{Real}(kwargs[:critical_loads_kw])
    end
    return if adapter == "storage"
        storage_observation(constructor, case, kwargs)
    elseif adapter == "thermal_context"
        thermal_context_observation(constructor, case, kwargs)
    elseif adapter == "ghp"
        context = get(case, "context", Dict())
        if haskey(kwargs, :ghpghx_inputs)
            keys(context) == Set(["scenario"]) || error("GHP sizing fixtures require standalone Scenario context")
            manifest = TOML.parsefile(joinpath(DOCS_DIR, "..", "julia_src", "Manifest.toml"))
            entry = only(manifest["deps"]["GhpGhx"])
            Base.PkgId(GhpGhx).uuid == UUID(entry["uuid"]) && pkgversion(GhpGhx) == VersionNumber(entry["version"]) &&
                bytes2hex(Pkg.GitTools.tree_hash(pkgdir(GhpGhx))) == entry["git-tree-sha1"] ||
                error("Loaded GhpGhx does not match the manifest pin")
            scenario = constructor_fixture_input(context["scenario"])
            haskey(scenario, "GHP") && error("GHP sizing inputs must be supplied by the fixture's input fields")
            scenario["GHP"] = Dict{String, Any}(string(key) => value for (key, value) in kwargs)
            return only(REopt.Scenario(scenario).ghp_option_list)
        end
        allowed = ("sector", "federal_procurement_type")
        issubset(keys(context), allowed) || error("Unknown GHP fixture context in $(case["id"])")
        response = only(pop!(kwargs, :ghpghx_responses))
        constructor(response, Dict{String, Any}(string(key) => value for (key, value) in kwargs);
                    sector=get(context, "sector", "commercial/industrial"),
                    federal_procurement_type=get(context, "federal_procurement_type", ""))
    elseif adapter == "chp"
        context = case["context"]
        allowed = ("electric_load_pattern", "sector", "federal_procurement_type", "off_grid_flag", "time_steps_per_hour",
                   "boiler_production_type", "average_boiler_fuel_load", "average_cooling_load_kw", "absorption_chiller_cop", "year")
        issubset(keys(context), allowed) || error("Unknown CHP fixture context in $(case["id"])")
        time_steps_per_hour = get(context, "time_steps_per_hour", 1)
        load = repeat(hourly_fixture_series(context["electric_load_pattern"]); inner=time_steps_per_hour)
        boiler_load = get(context, "average_boiler_fuel_load", nothing)
        include_cooling = pop!(kwargs, :include_cooling_in_chp_size, false)
        cooling_load = get(context, "average_cooling_load_kw", nothing)
        chiller_cop = get(context, "absorption_chiller_cop", nothing)
        if haskey(kwargs, :unavailability_periods)
            kwargs[:unavailability_periods] = Dict[period for period in kwargs[:unavailability_periods]]
        end
        constructor(Dict{String, Any}(string(key) => value for (key, value) in kwargs);
                    electric_load_series_kw=load, time_steps_per_hour,
                    existing_boiler=fixture_boiler(context),
                    avg_boiler_fuel_load_mmbtu_per_hour=isnothing(boiler_load) ? nothing : Float64(boiler_load),
                    avg_cooling_load_kw=isnothing(cooling_load) ? nothing : Float64(cooling_load),
                    absorption_chiller_cop=isnothing(chiller_cop) ? nothing : Float64(chiller_cop),
                    include_cooling_in_chp_size=include_cooling,
                    year=get(context, "year", 2017),
                    sector=get(context, "sector", "commercial/industrial"),
                    federal_procurement_type=get(context, "federal_procurement_type", ""),
                    off_grid_flag=get(context, "off_grid_flag", false))
    else
        constructor(; kwargs...)
    end
end

function constructor_observation(constructor, storage_type, case, adapter)
    CONSTRUCTOR_HTTP_FAILURE[] = false
    result = if haskey(case, "http")
        pending = copy(case["http"])
        CONSTRUCTOR_HTTP_FIXTURE[] = pending
        try
            observed = withenv("URDB_API_KEY" => "docs-fixture-key") do
                observe_constructor(constructor, case, adapter)
            end
            isempty(pending) || error("Unused HTTP responses in constructor probe $(case["id"])")
            observed
        finally
            CONSTRUCTOR_HTTP_FIXTURE[] = nothing
        end
    else
        observe_constructor(constructor, case, adapter)
    end
    CONSTRUCTOR_HTTP_FAILURE[] && error("Unexpected HTTP request in constructor probe $(case["id"])")
    result isa storage_type || error("Unexpected result type for $(case["id"]): $(typeof(result))")
    return Dict("id" => case["id"], "stage" => "accepted", "absent" => [],
                "values" => Dict(name => getproperty(result, Symbol(name)) for name in keys(case["expected"])))
end

function julia_constructor_fixtures()
    fixtures = Dict()
    for filename in ("julia_constructor_probes.json", "julia_thermal_constructor_probes.json",
                     "julia_storage_constructor_probes.json", "julia_thermal_context_constructor_probes.json",
                     "julia_financial_constructor_probes.json", "julia_load_constructor_probes.json",
                     "julia_grid_constructor_probes.json", "julia_chp_constructor_probes.json",
                     "julia_ghp_constructor_probes.json")
        batch = JSON.parsefile(joinpath(DOCS_DIR, "data", filename))
        isempty(intersect(keys(fixtures), keys(batch))) || error("Duplicate Julia constructor fixtures in $filename")
        merge!(fixtures, batch)
    end
    return fixtures
end

function constructor_snapshot(scope)
    fixtures = julia_constructor_fixtures()
    mapped = JSON.parsefile(joinpath(DOCS_DIR, "data", "julia_topics.json"))
    approved_api = JSON.parsefile(joinpath(DOCS_DIR, "data", "topics.json"))["inputs"]
    groups, observations = Dict(), []
    for (group, config) in sort!(collect(fixtures); by=first)
        symbol = mapped[group]["symbol"]
        constructor = getproperty(REopt, Symbol(symbol))
        adapter = get(config, "adapter", "keywords")
        adapter in ("keywords", "storage", "thermal_context", "chp", "ghp") || error("Unknown constructor adapter for $group")
        declaration_type = getproperty(REopt, Symbol(get(mapped[group], "storage_type", symbol)))
        storage_type = adapter == "storage" ? constructor : declaration_type
        isstructtype(storage_type) || error("Expected a pinned REopt storage type for $group")
        source = origin(config["file"], symbol)
        isfile(joinpath(pin.source, source["file"])) || error("Missing pinned source file for $group")
        cases = config["cases"]
        results = constructor_observation.(Ref(constructor), Ref(storage_type), cases, Ref(adapter))
        append!(observations, results)
        by_id = Dict(case["id"] => case["values"] for case in results)
        baseline = first(results)["values"]
        fields = get(config, "fields", collect(keys(baseline)))
        issubset(fields, keys(baseline)) || error("Exported fields must have baseline observations for $group")
        input_constructor = adapter == "storage" ? declaration_type : constructor
        keywords = Set(string(keyword) for method in methods(input_constructor) if method.module === REopt
                       for keyword in Base.kwarg_decl(method))
        issubset(fields, keywords) || error("Exported fields are not public constructor keywords for $group")
        conditional = get(config, "conditional", Dict())
        calculated_rules = get(config, "calculated", Dict())
        isempty(intersect(keys(conditional), keys(calculated_rules))) || error("Duplicate omission rules for $group")
        issubset(union(keys(conditional), keys(calculated_rules)), fields) ||
            error("Dynamic rules must target exported fields for $group")
        haskey(approved_api, group) || error("Unmapped API group $group")
        isempty(fields) && continue
        rows = []
        for field in sort(fields)
            type = fieldtype(storage_type, Symbol(field))
            values = [row["values"][field] for row in results if haskey(row["values"], field)]
            if haskey(conditional, field)
                rule = conditional[field]
                default = Dict("kind" => "conditional", "source" => source, "domains" => rule["domains"],
                               "cases" => [Dict("when" => case["when"], "probe_id" => case["probe"],
                                                "value" => by_id[case["probe"]][field]) for case in rule["cases"]])
            elseif haskey(calculated_rules, field)
                default = calculated(config["file"], symbol, calculated_rules[field])
            else
                default = Dict("kind" => "static", "source" => source, "value" => baseline[field])
            end

            shape = property_shape(type, values)
            push!(rows, Dict(
                "id" => "$group.$field", "native_type" => string(type), "shape" => shape,
                "description" => "Verified standalone constructor omission behavior; not an API default.",
                "source" => source,
                "units" => Dict("status" => "unknown", "reason" => "Units are not verified by this constructor probe."),
                "accepts_null" => shape["type"] == "null" ||
                                  (shape["type"] isa Vector && "null" in shape["type"]),
                "omission" => "allowed",
                "required_when" => [], "bounds" => Dict(), "choices" => [],
                "standalone_julia" => default,
            ))
        end
        groups[group] = Dict("fields" => rows, "constraints" => Dict("possible_sets" => [], "rules" => []))
    end
    snapshot = Dict("schema_version" => 1, "api_major" => 3, "scope" => scope,
                    "reopt_jl" => Dict("version" => string(pin.version), "tree_hash" => pin.tree_hash),
                    "groups" => groups)
    if scope == "full"
        keys(mapped) == keys(approved_api) || error("Julia mappings differ from the approved API groups")
        api_only_groups = Set(group for (group, entry) in mapped if entry["status"] == "api_only")
        Set(keys(fixtures)) == setdiff(Set(keys(mapped)), api_only_groups) ||
            error("Full Julia export requires probes for every mapped non-API-only group")
        transformed = Set("$group.$name" for (group, config) in fixtures for case in config["cases"]
                          for name in keys(get(case, "transformed", Dict())))
        wrapper = ["$group.$name" for (group, entry) in mapped for name in keys(get(entry, "api_wrapper_fields", Dict()))]
        snapshot["input_coverage"] = Dict("transformed_fields" => sort!(collect(transformed)),
                                          "api_wrapper_fields" => sort!(wrapper),
                                          "api_only_groups" => sort!(collect(api_only_groups)))
    end
    filename = scope == "full" ? "reopt_jl_schema.json" : "reopt_jl_schema.partial.json"
    return ((filename, snapshot), ("julia_constructor_evidence.json", observations))
end

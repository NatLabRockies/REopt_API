using Test

include(joinpath(@__DIR__, "..", "tools", "verify_julia_pin.jl"))
pin = verify_julia_pin(joinpath(@__DIR__, "..", "..", "julia_src"))

import REopt

Base.PkgId(REopt).uuid == pin.uuid && pkgversion(REopt) == pin.version && realpath(pkgdir(REopt)) == pin.source ||
    error("The loaded REopt package does not match the verified pin")
println("Julia $VERSION, registered REopt $(pin.version), tree $(pin.tree_hash)")

@testset "Standalone Julia pilot evidence" begin
    @testset "PV cost sizing" begin
        roof = REopt.get_pv_cost_params(; electric_load_annual_kwh=2_000_000.0, array_type=1,
                                       site_roof_squarefeet=50_000)
        @test roof[3] == 3
        @test roof[1] == 1772  # USD/kW, class 3 rooftop average
        small = REopt.get_pv_cost_params(; size_class=1, array_type=1)
        @test small[1] == 3239  # USD/kW, class 1 rooftop average
        @test_throws "Length mismatch" REopt.get_pv_cost_params(;
            size_class=1, installed_cost_per_kw=[1700.0, 1500.0], tech_sizes_for_cost_curve=[50.0])
    end

    @testset "Electric storage cost sizing" begin
        small = REopt.get_electric_storage_cost_params(; electric_load_annual_peak=35.0, electric_load_average=15.0)
        large = @test_logs (:warn, r"greater than largest size class upper bound") REopt.get_electric_storage_cost_params(;
            electric_load_annual_peak=8_760_000.0, electric_load_average=8760.0)
        @test (small[4], small[1], small[2]) == (1, 705, 616)  # class, USD/kW, USD/kWh
        @test (large[4], large[1], large[2]) == (4, 378, 236)
        explicit = REopt.get_electric_storage_cost_params(; size_class=2, installed_cost_per_kw=450.0,
                                                          installed_cost_per_kwh=300.0, installed_cost_constant=1200.0)
        @test (explicit[4], explicit[1], explicit[2], explicit[3]) == (2, 450, 300, 1200)
        clamped = @test_logs (:warn, r"using size class 1 instead") REopt.get_electric_storage_cost_params(; size_class=0)
        @test clamped[4] == 1
    end

    @testset "Generator cost and replacements" begin
        for (off_grid, outage_only, cost) in ((false, true, 650), (false, false, 800), (true, false, 880))
            generator = REopt.Generator(; off_grid_flag=off_grid, only_runs_during_grid_outage=outage_only)
            @test generator.installed_cost_per_kw == cost  # USD/kW
        end
        grid = REopt.Generator()
        @test grid.replace_cost_per_kw == 0
        off_grid = REopt.Generator(; off_grid_flag=true, installed_cost_per_kw=900.0)
        @test off_grid.installed_cost_per_kw == 900
        @test off_grid.replace_cost_per_kw == 900
        @test off_grid.replacement_year == 10
    end

    @testset "CHP prime mover and class selection" begin
        thermal = REopt.get_chp_defaults_prime_mover_size_class(; hot_water_or_steam="hot_water",
            avg_boiler_fuel_load_mmbtu_per_hour=28.0, include_cooling_in_chp_size=false)
        @test thermal["prime_mover"] == "combustion_turbine"
        @test thermal["size_class"] == 2
        @test thermal["chp_elec_size_heuristic_kw"] > 3500  # kW
        electric = REopt.get_chp_defaults_prime_mover_size_class(; prime_mover="micro_turbine",
            avg_electric_load_kw=885.0247784246575, max_electric_load_kw=1427.334, is_electric_only=true)
        @test electric["size_class"] == 3
    end
end

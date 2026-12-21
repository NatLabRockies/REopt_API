using Test

include(joinpath(@__DIR__, "..", "tools", "verify_julia_pin.jl"))
pin = verify_julia_pin(joinpath(@__DIR__, "..", "..", "julia_src"))

import REopt

Base.PkgId(REopt).uuid == pin.uuid && pkgversion(REopt) == pin.version && realpath(pkgdir(REopt)) == pin.source ||
    error("The loaded REopt package does not match the verified pin")

@testset "Financial sector-derived defaults" begin
    commercial = REopt.get_sector_defaults(; sector="commercial/industrial", struct_name="Financial")
    federal = REopt.get_sector_defaults(; sector="federal", federal_procurement_type="fedowned_dirpurch",
                                       federal_sector_state="CO", struct_name="Financial")
    @test commercial["offtaker_discount_rate_fraction"] == 0.0586
    @test federal["offtaker_discount_rate_fraction"] == 0.045
end

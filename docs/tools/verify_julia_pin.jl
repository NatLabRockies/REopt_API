using Pkg
using TOML
using UUIDs

function verify_julia_pin(pin_dir)
    project = TOML.parsefile(joinpath(pin_dir, "Project.toml"))
    manifest = TOML.parsefile(joinpath(pin_dir, "Manifest.toml"))
    expected_runtime = VersionNumber(manifest["julia_version"])
    VERSION == expected_runtime || error("Julia runtime $VERSION does not match the manifest pin $expected_runtime")

    entries = manifest["deps"]["REopt"]
    length(entries) == 1 || error("Expected exactly one registered REopt entry in the manifest")
    entry = only(entries)
    uuid = UUID(project["deps"]["REopt"])
    UUID(entry["uuid"]) == uuid || error("REopt UUID differs between the project and manifest")
    version = VersionNumber(entry["version"])
    tree_hash = entry["git-tree-sha1"]

    package = get(Pkg.dependencies(), uuid, nothing)
    isnothing(package) && error("The active Julia project does not contain pinned REopt $uuid")
    package.name == "REopt" && package.is_tracking_registry ||
        error("The active project must use the registered REopt package")
    package.version == version && package.tree_hash == tree_hash ||
        error("Active REopt version/tree does not match pin $version / $tree_hash")
    !isnothing(package.source) && isdir(package.source) ||
        error("Pinned REopt source is not installed; instantiate the pinned project before probing")
    bytes2hex(Pkg.GitTools.tree_hash(package.source)) == tree_hash ||
        error("Installed REopt source tree differs from the pinned tree $tree_hash")

    return (; uuid, version, tree_hash, source=realpath(package.source))
end

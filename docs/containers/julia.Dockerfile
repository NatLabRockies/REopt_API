ARG JULIA_VERSION
FROM julia:${JULIA_VERSION}

ARG JULIA_VERSION
ENV XPRESS_JL_SKIP_LIB_CHECK=True \
    JULIA_PKG_PRECOMPILE_AUTO=0
WORKDIR /opt/julia_src

COPY Project.toml Manifest.toml ./
RUN sha256sum Project.toml Manifest.toml > /tmp/reopt-julia-pins.sha256 \
    && julia --startup-file=no --project=/opt/julia_src -e \
       'VERSION == VersionNumber(only(ARGS)) || error("Julia image does not match manifest"); using Pkg; Pkg.instantiate(; allow_autoprecomp=false); import REopt' "$JULIA_VERSION" \
    && sha256sum -c /tmp/reopt-julia-pins.sha256

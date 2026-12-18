# Documentation migration progress

- [ ] Phase 0: Pre-flight audit and environment setup (not run as a separate phase).
- [x] Phase 1: Sphinx, MyST, PyData theme, and multiversion scaffold.
- [ ] Phase 2: Schema extraction and generated tables.
- [ ] Phase 3: Content migration.
- [ ] Phase 4: PDF build and print-safe content.
- [ ] Phase 5: CI checks and GitHub Pages deployment.
- [ ] Phase 6: Contributor guide and handoff.

## Phase 1 verification

- `make -C docs html` passed with zero warnings, and `docs/build/html/index.html` was generated.
- `sphinx-multiversion -W docs\source output` passed in an isolated Git fixture. It built `main` and a test release above the floor, skipped a tag below the floor and a tag without Sphinx sources, and rendered same-page version switch links.
- The release floor is `v3.25.0`. The existing repository tag predates the scaffold and will not produce a docs build. No repository branches or tags were changed.
- The PDF link is in place; the PDF build and publication are deferred to Phases 4 and 5. The `sync-docs` target requires the scripts from Phase 2.

To find the Phase 1 commit SHA, run `git log -1 --diff-filter=A --format=%H -- docs/AGENT_PROGRESS.md`.

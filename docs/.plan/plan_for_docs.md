*Note: the links and images in this document may point to external sources. Please review them before opening.*

# REopt Consolidated Documentation — Autonomous Execution Plan

**Target Repository:** `NatLabRockies/REopt_API` (Consolidated Sphinx Documentation Hub)  
**Linked Repository:** `NatLabRockies/REopt.jl` (Retains `Documenter.jl` strictly as Julia Developer API Reference)  
**Locked Architecture:** Option A — In-Repo Sphinx (`REopt_API/docs/`) + GitHub Pages + `sphinx-multiversion` (SAM Help Pattern)  
**Toolchain:** Sphinx, MyST Markdown (`.md`), `pydata-sphinx-theme`, XeLaTeX PDF Export, GitHub Actions CI Drift Gate  
**Intended Executor:** Autonomous AI Coding Agent (step-by-step, deterministic, zero-ambiguity execution)

---

## 1. Autonomous Agent Operating Protocol

Read and obey these rules **before** executing Phase 0. Do not deviate from them.

1. **Sequential Gate Execution:** Execute phases strictly in order (`Phase 0` $\rightarrow$ `Phase 6`). **Never** start Phase $N+1$ until every command in Phase $N$'s **Verification Gate** exits with status code `0`.
2. **State Tracking:** Maintain `docs/AGENT_PROGRESS.md` from Phase 0 onward. After completing each phase, check off the completed items, record the Git commit SHA, and immediately proceed to the next phase without waiting for human confirmation.
3. **Atomic Commits:** Commit your work at the end of every phase using the format `docs(phase-N): <concise summary>`.
4. **Self-Healing & Escalation Rule:** If a verification command fails:
   - Read the exact error message and fix the root cause (up to 3 retry attempts per error).
   - Never silence errors by removing `-W` from `sphinx-build` or disabling the Drift Gate.
   - If an external dependency (e.g., Docker daemon or TeXLive) is unavailable in the local environment, document the exact missing prerequisite in `docs/BLOCKERS.md`, complete all remaining non-blocked files/steps, and mark only that specific verification item as `PENDING_ENV`.
5. **Never Hand-Edit Generated Files:** Never manually edit any file inside `docs/source/_generated/` or `docs/schemas/`. Always modify the exporter or generator script in `docs/scripts/` and re-run it.
6. **Strict Naming & Formatting Conventions (Adapted from SAM Help Build Guide):**
   - **Chapter folders:** `lowercase-with-hyphens` (e.g., `user-guide/`, `api-reference/`).
   - **Topic files:** `lowercase_with_underscores.md` (e.g., `electric_storage.md`).
   - **Reusable snippets:** `docs/source/includes/snip_<topic>.md`.
   - **Images:** `docs/source/_static/images/<descriptive_name>.png`.
   - **Headings:** Maximum 3 levels (`#` Title, `##` Section, `###` Subsection). Every topic file must start with a single `#` H1 heading. Never skip heading levels.
   - **Snippet Hygiene:** Files in `docs/source/includes/` must **never** contain `#` H1 headings or cross-reference anchor targets `(target-name)=`, because including a snippet in multiple pages causes duplicate target build errors.
   - **Whitespace:** Spaces only (never tabs, except inside `docs/Makefile` recipes where GNU Make requires tabs).
7. **Human-Only Boundary:** Do **not** attempt to change GitHub repository settings, modify external web servers (`reopt.nlr.gov`), or push to `NatLabRockies/REopt.jl` unless explicitly granted write access. Record those items in `docs/HUMAN_HANDOFF.md` during Phase 6.

---

## 2. Architecture & 3-Layer Governance Summary

This setup consolidates REopt's fragmented documentation into **two places total**: `REopt_API/docs/` (all user-facing Web Tool, API, modeling, and defaults documentation) and `REopt.jl`'s existing `Documenter.jl` site (Julia package internals). Because `REopt_API` pins a specific `REopt.jl` Docker image, Git tags in `REopt_API` atomically lock API code, model version, HTML docs, and downloadable PDFs together.

| Layer | Directory / Files | Owner | Update Mechanism |
| :--- | :--- | :--- | :--- |
| **Layer 1: Source of Truth** | `REopt.jl` structs & `REopt_API` schemas $\rightarrow$ `docs/schemas/*.json` | Automated Exporters | `export_reopt_jl_schema.jl` & `export_api_schema.py` |
| **Layer 2: Generated Docs** | `docs/source/_generated/defaults/*.md` | Machine-Owned | `generate_doc_tables.py` (MyST `{list-table}` + stub detector) |
| **Layer 3: Narrative & Snippets** | `docs/source/{user-guide,technologies,api-reference,julia-package}/` & `docs/source/includes/` | Human / Agent Prose | Modular MyST `.md` files pulling Layer 2 via `{include}` |
| **Enforcement Gate** | `.github/workflows/docs-pr-check.yml` | GitHub Actions CI | Fails PR if `git diff --exit-code docs/schemas/ docs/source/_generated/` is non-zero |

---

## 3. Phased Autonomous Execution Plan

### Phase 0: Pre-Flight Audit, Branch Creation & Environment Setup

**Objective:** Create an isolated working branch, discover where `REopt_API` pins `REopt.jl` and defines its API input schemas, and set up the Python documentation environment.

#### Step-by-Step Instructions

1. Ensure you are in the root of `NatLabRockies/REopt_API` on an up-to-date `main` branch, then create the feature branch:
   ```bash
   git checkout main
   git pull origin main
   git checkout -b docs/sphinx-consolidation
   ```

2. Audit the repository using search commands (`find`, `grep`, or `rg`) to locate:
   - **Item A (REopt.jl Pin):** Where the `REopt.jl` Docker image tag, Julia environment, or package version is pinned (check `Dockerfile*`, `docker-compose*.yml`, `julia_envs/Project.toml`, or `.github/workflows/`).
   - **Item B (API Input Schemas & Help Endpoint):** Where `REopt_API` defines v3 input models, defaults, validation bounds, and the `/v3/help` endpoint (check `reoptjl/models.py`, `reoptjl/validators.py`, `reoptjl/views.py`, `reoptjl/src/`).
   - **Item C (Existing Docs / Legacy Files):** Any existing `docs/`, `wiki/`, or OpenAPI/Swagger specs in the repo.
   - **Item D (Latest Git Tag):** Run `git tag --list "v*" --sort=-v:refname | head -n 5` to determine the current release version so you can set the floor tag in `smv_tag_whitelist` during Phase 1.

3. Create `docs/MIGRATION_NOTES.md` recording Items A–D with exact file paths and line references.

4. Create `docs/AGENT_PROGRESS.md` with a checklist of Phases 0–6 to track your autonomous execution state.

5. Create and activate an isolated Python 3.12 virtual environment:
   ```bash
   python3 -m venv .venv-docs
   source .venv-docs/bin/activate
   ```

6. Append the following entries to `.gitignore` (avoiding duplicates):
   ```text
   .venv-docs/
   docs/build/
   docs/migration_raw/
   ```

#### Verification Gate (Phase 0)
```bash
git branch --show-current | grep -q "^docs/sphinx-consolidation$"
test -f docs/MIGRATION_NOTES.md
test -f docs/AGENT_PROGRESS.md
python --version
```
*All commands must exit `0`.* Commit with: `git add .gitignore docs/MIGRATION_NOTES.md docs/AGENT_PROGRESS.md && git commit -m "docs(phase-0): pre-flight audit and environment setup"`.

---

### Phase 1: Sphinx Scaffold, `pydata-sphinx-theme`, Multiversion Config & Makefile

**Objective:** Build the complete Sphinx + MyST Markdown + `pydata-sphinx-theme` + `sphinx-multiversion` scaffold inside `REopt_API/docs/` and verify a zero-warning HTML build.

#### Step-by-Step Instructions

1. Create the exact directory tree inside `REopt_API`:
   ```bash
   mkdir -p docs/schemas \
            docs/scripts \
            docs/source/_static/images \
            docs/source/_templates \
            docs/source/_generated/defaults \
            docs/source/includes \
            docs/source/user-guide \
            docs/source/technologies \
            docs/source/api-reference \
            docs/source/julia-package \
            docs/source/archive
   ```

2. Create `docs/requirements.txt`:
   ```text
   sphinx>=7.4,<9.0
   pydata-sphinx-theme>=0.16.0
   myst-parser>=3.0.1
   sphinx-copybutton>=0.5.2
   sphinx-design>=0.6.1
   sphinxcontrib-openapi>=0.8.4
   sphinx-multiversion>=0.2.4
   ```

3. Install dependencies into `.venv-docs`:
   ```bash
   pip install --upgrade pip
   pip install -r docs/requirements.txt
   ```

4. Create `docs/source/conf.py` configured specifically for **`pydata-sphinx-theme`** (including top-bar navigation, built-in light/dark mode switcher, GitHub icon links, "Edit this page" button, Bootstrap sidebar navigation, and `sphinx-multiversion`). Update `smv_tag_whitelist` based on Item D from Phase 0 so older pre-Sphinx tags are excluded:
   ```python
   project = "REopt Documentation"
   copyright = "2026, National Laboratory of the Rockies"
   author = "REopt Development Team"

   extensions = [
       "myst_parser",
       "sphinx_copybutton",
       "sphinx_design",
       "sphinxcontrib.openapi",
       "sphinx.ext.mathjax",
       "sphinx.ext.intersphinx",
       "sphinx_multiversion",
   ]

   myst_enable_extensions = [
       "amsmath",
       "colon_fence",
       "deflist",
       "dollarmath",
       "fieldlist",
       "substitution",
       "tasklist",
   ]

   source_suffix = {
       ".md": "markdown",
       ".rst": "restructuredtext",
   }

   templates_path = ["_templates"]
   exclude_patterns = ["_build", "Thumbs.db", ".DS_Store", "archive/*", "includes/*"]

   # PyData Sphinx Theme configuration
   html_theme = "pydata_sphinx_theme"
   html_static_path = ["_static"]
   html_css_files = ["custom.css"]
   html_title = "REopt Documentation"

   html_context = {
       "github_user": "NatLabRockies",
       "github_repo": "REopt_API",
       "github_version": "main",
       "doc_path": "docs/source",
   }

   html_theme_options = {
       "github_url": "https://github.com/NatLabRockies/REopt_API",
       "icon_links": [
           {
               "name": "REopt.jl Julia Docs",
               "url": "https://natlabrockies.github.io/REopt.jl/dev/",
               "icon": "fa-solid fa-code",
               "type": "fontawesome",
           },
       ],
       "use_edit_page_button": True,
       "show_toc_level": 2,
       "navigation_with_keys": True,
       "navbar_align": "left",
       "header_links_before_dropdown": 4,
       "navbar_end": ["theme-switcher", "navbar-icon-links"],
       "secondary_sidebar_items": ["page-toc", "edit-this-page", "sourcelink"],
       "footer_start": ["copyright"],
       "footer_end": ["sphinx-version", "theme-version"],
   }

   # Place PyData's left navigation + our multiversion & PDF download widget in the primary sidebar
   html_sidebars = {
       "**": [
           "sidebar-nav-bs",
           "versioning.html",
       ]
   }

   # sphinx-multiversion settings (adjust floor tag to your first Sphinx release)
   smv_branch_whitelist = r"^main$"
   smv_tag_whitelist = r"^v3\.(2[5-9]|[3-9]\d)\.\d+$"
   smv_remote_whitelist = r"^origin$"
   smv_released_pattern = r"^refs/tags/v.*$"

   # Linkcheck allowlist for rate-limited or auth-gated external domains if needed
   linkcheck_ignore = []

   # LaTeX / XeLaTeX PDF configuration
   latex_engine = "xelatex"
   latex_documents = [
       (
           "index",
           "reopt-user-manual.tex",
           "REopt User Manual and API Reference",
           "National Laboratory of the Rockies",
           "manual",
       ),
   ]
   latex_elements = {
       "papersize": "letterpaper",
       "pointsize": "10pt",
       "preamble": r"""
   \usepackage{longtable}
   \usepackage{booktabs}
   """,
   }
   ```

5. Create `docs/source/_templates/versioning.html` using `pydata-sphinx-theme`'s native Bootstrap 5 utility classes and theme CSS variables so it adapts cleanly to both light and dark modes:
   ```html
   <div class="sidebar-version-box mt-3 pt-3" style="border-top: 1px solid var(--pst-color-border);">
     <p class="fw-semibold mb-2">Offline Manual</p>
     <a href="{{ pathto('_static/reopt-user-manual.pdf', 1) }}" class="btn btn-sm btn-primary w-100 mb-3">
       Download PDF ({{ current_version.name if current_version else 'latest' }})
     </a>

     {% if versions %}
     <p class="fw-semibold mb-2">Version: {{ current_version.name }}</p>
     <select class="form-select form-select-sm" aria-label="Documentation version" onchange="window.location.href=this.value">
       {% for item in versions.branches %}
       <option value="{{ item.url }}" {% if item.name == current_version.name %}selected{% endif %}>
         {{ item.name }} (dev)
       </option>
       {% endfor %}
       {% for item in versions.tags|reverse %}
       <option value="{{ item.url }}" {% if item.name == current_version.name %}selected{% endif %}>
         {{ item.name }}
       </option>
       {% endfor %}
     </select>
     {% endif %}
   </div>
   ```

6. Create `docs/source/_static/custom.css`:
   ```css
   /* Ensure wide parameter tables wrap cleanly inside pydata-sphinx-theme */
   table.docutils td,
   table.docutils th {
     white-space: normal;
     word-break: break-word;
   }
   ```

7. Create `docs/source/index.md`:
   ````markdown
   # REopt Documentation

   Welcome to the unified documentation for the **REopt** techno-economic energy optimization platform, covering the Web Tool User Manual, REST API (`REopt_API`), technology modeling assumptions, and default parameter values powered by `REopt.jl`.

   ```{toctree}
   :maxdepth: 2
   :caption: Documentation Sections

   user-guide/index
   technologies/index
   api-reference/index
   julia-package/index
   ```
   ````

8. Create placeholder `index.md` files in each of the four chapter folders:
   - `docs/source/user-guide/index.md` (`# User Guide`)
   - `docs/source/technologies/index.md` (`# Technologies and Defaults`)
   - `docs/source/api-reference/index.md` (`# REST API Reference`)
   - `docs/source/julia-package/index.md` (`# REopt.jl Julia Package`)

9. Create `docs/Makefile` (ensure recipe lines are indented with literal **tabs**):
   ```makefile
   SPHINXBUILD   = sphinx-build
   SOURCEDIR     = source
   BUILDDIR      = build

   .PHONY: help clean sync-docs html latexpdf linkcheck

   help:
   	@echo "Targets: sync-docs | html | latexpdf | linkcheck | clean"

   clean:
   	rm -rf $(BUILDDIR)

   sync-docs:
   	python scripts/export_api_schema.py
   	python scripts/generate_doc_tables.py

   html:
   	$(SPHINXBUILD) -W --keep-going -b html $(SOURCEDIR) $(BUILDDIR)/html

   latexpdf:
   	$(SPHINXBUILD) -b latex $(SOURCEDIR) $(BUILDDIR)/latex
   	cd $(BUILDDIR)/latex && latexmk -xelatex -interaction=nonstopmode reopt-user-manual.tex

   linkcheck:
   	$(SPHINXBUILD) -b linkcheck $(SOURCEDIR) $(BUILDDIR)/linkcheck
   ```

#### Verification Gate (Phase 1)
```bash
make -C docs html
test -f docs/build/html/index.html
```
*Must exit `0` with zero Sphinx warnings.* Update `docs/AGENT_PROGRESS.md` and commit: `git add docs/ && git commit -m "docs(phase-1): scaffold Sphinx, MyST, pydata-sphinx-theme, and multiversion config"`.

---

### Phase 2: Automated Schema Extraction & Table Generation Pipeline

**Objective:** Build deterministic exporters for `REopt.jl` and `REopt_API` plus the Markdown table and new-technology stub generator so default tables never require manual maintenance.

#### Step-by-Step Instructions

1. **Create `docs/scripts/export_reopt_jl_schema.jl`:**
   - Write a Julia script designed to execute inside the pinned `REopt.jl` Docker image (or local Julia environment identified in Phase 0).
   - Inspect all input technology structs and default dictionaries in `REopt` (e.g., `PV`, `ElectricStorage`, `Wind`, `Generator`, `CHP`, `GHP`, `Boiler`, `ElectricChiller`, `AbsorptionChiller`, `HotThermalStorage`, `ColdThermalStorage`, `Financial`, `ElectricTariff`, `Site`, `ElectricLoad`).
   - Sort all technology keys and parameter lists alphabetically by `name` for 100% deterministic diffs.
   - Write `docs/schemas/reopt_jl_schema.json` matching this exact JSON contract:
     ```json
     {
       "reopt_jl_version": "1.x.x",
       "technologies": {
         "ElectricStorage": {
           "description": "Battery energy storage system inputs.",
           "parameters": [
             {
               "name": "installed_cost_per_kw",
               "type": "Float64",
               "default": 840.0,
               "units": "$/kW",
               "range": ">= 0",
               "description": "Total upfront power capacity cost.",
               "source": "NLR ATB"
             }
           ]
         }
       }
     }
     ```

2. **Create `docs/scripts/export_api_schema.py`:**
   - Using the paths recorded in `docs/MIGRATION_NOTES.md` (Item B), inspect `REopt_API`'s input models/serializers or invoke the internal `/v3/help` schema builder directly in Python (without requiring a live external server or network call).
   - Export two deterministic, `sort_keys=True`, `indent=2` JSON files:
     - `docs/schemas/reopt_api_inputs.json` (same `technologies` $\rightarrow$ `parameters` JSON contract as above, capturing API-level defaults, overrides, validation bounds, and API version).
     - `docs/schemas/openapi.json` (OpenAPI 3.0 spec covering all active REST endpoints; if Django REST Framework / `drf-spectacular` or an existing schema view is present, invoke it programmatically).

3. **Create `docs/scripts/generate_doc_tables.py`:**
   ```python
   import json
   import re
   import sys
   from pathlib import Path

   ROOT = Path(__file__).resolve().parents
   JL_SCHEMA = ROOT / "schemas" / "reopt_jl_schema.json"
   API_SCHEMA = ROOT / "schemas" / "reopt_api_inputs.json"
   GEN_DIR = ROOT / "source" / "_generated" / "defaults"
   TECH_DIR = ROOT / "source" / "technologies"


   def to_snake(name: str) -> str:
       s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
       return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s1).lower()


   def load_json(path: Path) -> dict:
       return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


   def escape_cell(val: object) -> str:
       return str(val).replace("\n", " ").strip()


   def render_table(params: list[dict]) -> str:
       lines = [
           "<!-- AUTO-GENERATED FILE: DO NOT EDIT MANUALLY -->",
           "",
           "```{list-table}",
           ":header-rows: 1",
           ":widths: 22 10 12 10 12 34",
           "",
           "* - Parameter",
           "  - Type",
           "  - Default",
           "  - Units",
           "  - Range",
           "  - Description",
       ]
       for p in sorted(params, key=lambda x: x["name"]):
           lines.extend([
               f"* - `{escape_cell(p['name'])}`",
               f"  - `{escape_cell(p.get('type', 'Any'))}`",
               f"  - `{escape_cell(p.get('default', 'N/A'))}`",
               f"  - {escape_cell(p.get('units', '-'))}",
               f"  - {escape_cell(p.get('range', '-'))}",
               f"  - {escape_cell(p.get('description', ''))}",
           ])
       lines.append("```")
       return "\n".join(lines) + "\n"


   def main() -> None:
       jl_techs = load_json(JL_SCHEMA).get("technologies", {})
       api_techs = load_json(API_SCHEMA).get("technologies", {})
       all_techs = sorted(set(jl_techs) | set(api_techs))

       GEN_DIR.mkdir(parents=True, exist_ok=True)
       TECH_DIR.mkdir(parents=True, exist_ok=True)

       expected_files = set()
       created_stubs = []

       for tech in all_techs:
           merged = {p["name"]: dict(p) for p in jl_techs.get(tech, {}).get("parameters", [])}
           for p in api_techs.get(tech, {}).get("parameters", []):
               merged.setdefault(p["name"], {}).update(p)

           out_file = GEN_DIR / f"{tech}.md"
           out_file.write_text(render_table(list(merged.values())), encoding="utf-8")
           expected_files.add(out_file.name)

           narrative_file = TECH_DIR / f"{to_snake(tech)}.md"
           if not narrative_file.exists():
               narrative_file.write_text(
                   f"# {tech}\n\n"
                   f"<!-- TODO: HUMAN_PROSE_REQUIRED -->\n"
                   f"*Conceptual modeling description pending.*\n\n"
                   f"## Inputs and Default Values\n\n"
                   f"```{{include}} ../_generated/defaults/{tech}.md\n```\n",
                   encoding="utf-8",
               )
               created_stubs.append(str(narrative_file.relative_to(ROOT)))

       for existing in GEN_DIR.glob("*.md"):
           if existing.name not in expected_files:
               existing.unlink()

       if created_stubs:
           print(f"WARNING: Created new technology stubs: {created_stubs}", file=sys.stderr)


   if __name__ == "__main__":
       main()
   ```

4. **Update `docs/Makefile` `sync-docs` target** if `export_reopt_jl_schema.jl` can be invoked locally via Docker or Julia; otherwise document the exact Docker invocation command in a `sync-jl` Makefile target.

#### Verification Gate (Phase 2)
```bash
# 1. Run exporters & generator
make -C docs sync-docs

# 2. Verify determinism (running a second time produces zero diff)
make -C docs sync-docs
git diff --exit-code docs/schemas/ docs/source/_generated/

# 3. Verify generated files exist
ls docs/source/_generated/defaults/*.md | head -n 5
```
*Additionally run two automated self-tests (then revert them):*
- **Drift Test:** Temporarily modify one numeric default in `docs/schemas/reopt_api_inputs.json` (or `reopt_jl_schema.json`), run `python docs/scripts/generate_doc_tables.py` and `make -C docs html`, grep `docs/build/html/` to confirm the new value renders without touching any narrative `.md` file, then revert the test edit.
- **New-Technology Stub Test:** Temporarily add a dummy `TestTech` entry to the JSON schema, run `python docs/scripts/generate_doc_tables.py`, confirm `docs/source/technologies/test_tech.md` is created with `TODO: HUMAN_PROSE_REQUIRED`, then delete `test_tech.md`, revert JSON, and re-run `generate_doc_tables.py` (confirming `TestTech.md` is auto-deleted from `_generated/defaults/`).

Update `docs/AGENT_PROGRESS.md` and commit: `git add docs/ && git commit -m "docs(phase-2): add schema exporters and automated table generator"`.

---

### Phase 3: Content Migration (`reopt-user-manual.pdf`, Wikis, Snippets & Context IDs)

**Objective:** Migrate all conceptual prose, equations, figures, and API guides into modular MyST Markdown files, replacing all static default tables with Phase 2 `{include}` directives and adopting SAM's `includes/` snippet pattern.

#### Step-by-Step Instructions

1. **Extract `reopt-user-manual.pdf`:**
   - Download `https://reopt.nlr.gov/tool/reopt-user-manual.pdf` (or use a locally provided copy) into `docs/migration_raw/`.
   - Install `pymupdf4llm` in `.venv-docs` (do **not** add it to `docs/requirements.txt`) and run a temporary extraction script to convert the PDF to raw Markdown and PNG images inside `docs/migration_raw/`.

2. **Migrate Content Using the Exact Folder Matrix:**

| Source Content | Target Directory | Migration Rules |
| :--- | :--- | :--- |
| Overview, Web Tool workflow, resilience concepts, financial analysis | `docs/source/user-guide/` | 1 `.md` file per logical chapter (`getting_started.md`, `resilience_modeling.md`, `financial_analysis.md`). Convert math to `$$ ... $$` LaTeX blocks. |
| Technology modeling assumptions (PV, Wind, Storage, CHP, GHP, Boiler, etc.) | `docs/source/technologies/` | Keep conceptual text & equations. **Delete all static default tables** and insert ```` ```{include} ../_generated/defaults/<TechName>.md ```` under `## Inputs and Default Values`. Remove `TODO: HUMAN_PROSE_REQUIRED` once prose is populated. |
| Shared text blocks used across multiple technologies (e.g., MACRS, availability losses) | `docs/source/includes/` | Save as `snip_<topic>.md` with **no H1 headings** and **no anchor targets**. Reference via `{include}`. |
| `REopt_API` Wiki / Developer Network (auth, polling `/job` & `/results`, rate limits) | `docs/source/api-reference/` | Create `authentication.md`, `workflow.md`, and `endpoints.md`. Embed `../../schemas/openapi.json` with ```` ```{openapi} ```` wrapped in ```` ```{only} html ```` (see Phase 4). |
| `REopt.jl` local install, solver setup (HiGHS, Xpress, Cbc) | `docs/source/julia-package/` | Create `quickstart.md` with prominent links to `https://natlabrockies.github.io/REopt.jl/dev/` for Julia API docstrings. |

3. **Establish Stable Help Context IDs (SAM Pattern):**
   - Keep topic filenames predictable (`chapter-name/topic_name.md`) and add explicit MyST anchor targets `(tech-electric-storage-defaults)=` above key sections so the REopt Web Tool UI can deep-link stably to `/technologies/electric_storage.html#tech-electric-storage-defaults`.

4. **Migrate Images:**
   - Copy all retained diagrams into `docs/source/_static/images/` using lowercase underscore names and reference them via `![Alt text](../_static/images/diagram.png)`.

5. **Wire Every Topic into Chapter `index.md` `{toctree}` Directives:**
   - Ensure zero orphaned `.md` files exist in `docs/source/`.

6. **Delete Temporary Raw Files:**
   ```bash
   rm -rf docs/migration_raw
   ```

#### Verification Gate (Phase 3)
```bash
make -C docs html
make -C docs linkcheck
! test -d docs/migration_raw
```
*Review `docs/build/linkcheck/output.txt`. Fix any genuinely broken links; add verified rate-limited/bot-blocked URLs to `linkcheck_ignore` in `conf.py` with an explanatory comment.* Update `docs/AGENT_PROGRESS.md` and commit: `git add docs/ && git commit -m "docs(phase-3): migrate manual, API guides, images, and reusable snippets"`.

---

### Phase 4: Automated XeLaTeX PDF Build & Print-Safe Guards

**Objective:** Verify that the entire Sphinx site compiles cleanly to `reopt-user-manual.pdf` via XeLaTeX with properly wrapped tables, equations, and figures, and connects to the sidebar PDF download button.

#### Step-by-Step Instructions

1. **Add Print-Safe Guards Around HTML-Only Directives:**
   - In `docs/source/api-reference/endpoints.md` (and any page containing interactive HTML widgets or `{openapi}` viewers), wrap the interactive block cleanly:
     ````markdown
     ```{only} html
     ```{openapi} ../../schemas/openapi.json
     ```
     ```

     ```{only} latex
     For the full interactive OpenAPI 3.0 endpoint explorer, visit the online REopt Documentation site.
     ```
     ````

2. **Compile the PDF Locally (if TeXLive is installed):**
   ```bash
   make -C docs latexpdf
   ```
   - If `latexmk` or `xelatex` is not installed in the container, check if you have `apt-get` permissions to install `texlive-xetex texlive-latex-extra texlive-fonts-recommended latexmk`. If not, log `PDF_LOCAL_BUILD` in `docs/BLOCKERS.md` (CI will still build it in Phase 5).

3. **Verify Table Widths & Static Placement:**
   - Confirm `docs/build/latex/reopt-user-manual.pdf` is generated and non-empty.
   - Verify local download wiring by copying the PDF to `docs/build/html/_static/reopt-user-manual.pdf` (note: do **not** commit compiled PDFs to Git; CI generates and attaches them per version during deployment).

#### Verification Gate (Phase 4)
```bash
make -C docs html
# If TeXLive is present:
make -C docs latexpdf
test -s docs/build/latex/reopt-user-manual.pdf
```
Update `docs/AGENT_PROGRESS.md` and commit: `git add docs/ && git commit -m "docs(phase-4): add print-safe guards and verify XeLaTeX PDF build"`.

---

### Phase 5: CI/CD Automation — PR Drift Gate & GitHub Pages Deployment

**Objective:** Implement automated PR validation (Schema Drift Gate + Stub Gate + Strict Build) and automated versioned HTML + PDF publishing to GitHub Pages via `sphinx-multiversion`.

#### Step-by-Step Instructions

1. Create `.github/workflows/docs-pr-check.yml`:
   ```yaml
   name: Docs Drift Gate & Build Check

   on:
     pull_request:
       branches: [main]
       paths:
         - "reoptjl/**"
         - "Dockerfile*"
         - "docs/**"

   jobs:
     docs-check:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v4

         - uses: actions/setup-python@v5
           with:
             python-version: "3.12"

         - name: Install Sphinx dependencies
           run: pip install -r docs/requirements.txt

         - name: Regenerate schemas and default tables
           run: make -C docs sync-docs

         - name: Drift Gate — fail if generated docs are stale
           run: |
             if ! git diff --exit-code docs/schemas/ docs/source/_generated/; then
               echo "::error::Generated docs are out of sync with code! Run 'make -C docs sync-docs' and commit the changes."
               exit 1
             fi

         - name: Stub Gate — warn on undocumented new technologies
           run: |
             if grep -rn "TODO: HUMAN_PROSE_REQUIRED" docs/source/technologies/; then
               echo "::warning::New technology stub detected — add conceptual modeling prose before release."
             fi

         - name: Strict HTML Build (zero warnings)
           run: make -C docs html
   ```

2. Create `.github/workflows/docs-deploy.yml` (uses `actions/deploy-pages@v4` so compiled PDFs never bloat Git history):
   ```yaml
   name: Build & Deploy Versioned Docs (GitHub Pages)

   on:
     push:
       branches: [main]
       tags: ["v*.*.*"]
     workflow_dispatch:

   permissions:
     contents: read
     pages: write
     id-token: write

   concurrency:
     group: "pages"
     cancel-in-progress: true

   jobs:
     build:
       runs-on: ubuntu-latest
       steps:
         - name: Checkout full history (required for sphinx-multiversion)
           uses: actions/checkout@v4
           with:
             fetch-depth: 0

         - uses: actions/setup-python@v5
           with:
             python-version: "3.12"

         - name: Install Sphinx & XeLaTeX dependencies
           run: |
             pip install -r docs/requirements.txt
             sudo apt-get update
             sudo apt-get install -y --no-install-recommends \
               texlive-xetex texlive-latex-extra texlive-fonts-recommended latexmk

         - name: Build multi-version HTML
           run: sphinx-multiversion docs/source docs/build/html

         - name: Build matching PDF for each published version
           run: |
             mkdir -p /tmp/pdf-worktree
             for ver_dir in docs/build/html/*/; do
               ver=$(basename "$ver_dir")
               echo "Building PDF for version: $ver"
               git worktree add --detach "/tmp/pdf-worktree/$ver" "$ver"
               sphinx-build -b latex "/tmp/pdf-worktree/$ver/docs/source" "/tmp/pdf-worktree/$ver/docs/build/latex"
               (cd "/tmp/pdf-worktree/$ver/docs/build/latex" && latexmk -xelatex -interaction=nonstopmode reopt-user-manual.tex)
               mkdir -p "docs/build/html/$ver/_static"
               cp "/tmp/pdf-worktree/$ver/docs/build/latex/reopt-user-manual.pdf" "docs/build/html/$ver/_static/reopt-user-manual.pdf"
               git worktree remove --force "/tmp/pdf-worktree/$ver"
             done

         - name: Create root redirect to latest stable tag & add .nojekyll
           run: |
             LATEST_TAG=$(git tag --list "v*" --sort=-v:refname | head -n 1)
             TARGET="${LATEST_TAG:-main}"
             if [ ! -d "docs/build/html/$TARGET" ]; then TARGET="main"; fi
             cat <<EOF > docs/build/html/index.html
             <!DOCTYPE html>
             <html><head>
               <meta http-equiv="refresh" content="0; url=./${TARGET}/index.html" />
               <link rel="canonical" href="./${TARGET}/index.html" />
             </head><body>Redirecting to <a href="./${TARGET}/index.html">${TARGET}</a>...</body></html>
             EOF
             touch docs/build/html/.nojekyll

         - name: Upload GitHub Pages artifact
           uses: actions/upload-pages-artifact@v3
           with:
             path: docs/build/html

     deploy:
       needs: build
       runs-on: ubuntu-latest
       environment:
         name: github-pages
         url: ${{ steps.deployment.outputs.page_url }}
       steps:
         - name: Deploy to GitHub Pages
           id: deployment
           uses: actions/deploy-pages@v4
   ```

#### Verification Gate (Phase 5)
```bash
# Validate YAML syntax of both workflows
python -c "import yaml, pathlib; [yaml.safe_load(p.read_text()) for p in pathlib.Path('.github/workflows').glob('docs-*.yml')]"
```
*(If `pyyaml` is not installed in `.venv-docs`, install it temporarily or run with system Python.)* Update `docs/AGENT_PROGRESS.md` and commit: `git add .github/workflows/docs-*.yml docs/AGENT_PROGRESS.md && git commit -m "docs(phase-5): add CI Drift Gate and GitHub Pages multiversion deployment"`.

---

### Phase 6: Contributor Guide, Fire Drill & Human Handoff Package

**Objective:** Publish the team contributor guide (modeled on the SAM Help Build Guide), execute an end-to-end automated fire drill, and generate the final handoff checklist for human repo admins.

#### Step-by-Step Instructions

1. **Create `docs/CONTRIBUTING_DOCS.md`** covering:
   - Local virtual environment setup (`python3 -m venv .venv-docs` + `pip install -r docs/requirements.txt`).
   - All `make -C docs` targets (`sync-docs`, `html`, `latexpdf`, `linkcheck`, `clean`).
   - File/folder naming conventions, 3-level heading limits, and `includes/snip_*.md` hygiene rules.
   - How to add a new technology (run `make -C docs sync-docs`, fill in the auto-generated stub in `docs/source/technologies/`, register it in `docs/source/technologies/index.md`).
   - How to archive a deprecated technology (move `.md` to `docs/source/archive/`, remove from `{toctree}`, verify zero broken `:doc:`/`:ref:` links with `make -C docs html`).
   - How the CI Drift Gate works on Pull Requests.

2. **Create `docs/HUMAN_HANDOFF.md`** containing the exact admin-only post-merge checklist from Section 4 below, plus any items logged in `docs/BLOCKERS.md` (if any).

3. **Run the End-to-End Automated Fire Drill:**
   - Clean build directory: `make -C docs clean`
   - Run full schema sync: `make -C docs sync-docs`
   - Verify clean git status on generated files: `git diff --exit-code docs/schemas/ docs/source/_generated/`
   - Run strict zero-warning HTML build: `make -C docs html`
   - Run external link check: `make -C docs linkcheck`

#### Verification Gate (Phase 6)
```bash
test -f docs/CONTRIBUTING_DOCS.md
test -f docs/HUMAN_HANDOFF.md
make -C docs clean && make -C docs sync-docs && make -C docs html
git status --short
```
Update `docs/AGENT_PROGRESS.md` marking all phases complete and commit: `git add docs/ && git commit -m "docs(phase-6): add contributor guide, handoff checklist, and verify clean build"`.

---

## 4. Human / Admin-Only Post-Merge Checklist

*The autonomous agent must **not** attempt these steps; a human maintainer executes them after merging `docs/sphinx-consolidation` into `main`:*

- [ ] **Enable GitHub Pages:** In `NatLabRockies/REopt_API` $\rightarrow$ **Settings** $\rightarrow$ **Pages** $\rightarrow$ **Build and deployment** $\rightarrow$ set **Source** to **GitHub Actions**.
- [ ] **Tag First Sphinx Release:** Push a release tag (e.g., `v3.25.0`) matching `smv_tag_whitelist` in `docs/source/conf.py` and verify the `Build & Deploy Versioned Docs` workflow publishes both `main` and the release tag with working PDF downloads.
- [ ] **Add `REopt.jl` Cross-Link Banner:** Open a quick PR in `NatLabRockies/REopt.jl` (`docs/src/index.md`) adding a top callout linking users to the new consolidated `REopt_API` GitHub Pages Sphinx site for Web Tool, API, and modeling manual documentation.
- [ ] **Redirect Legacy PDF URL:** Configure `https://reopt.nlr.gov/tool/reopt-user-manual.pdf` to HTTP 301/302 redirect to the new `stable` auto-built `reopt-user-manual.pdf` on GitHub Pages.
- [ ] **Archive Legacy Wiki:** Replace the `REopt_API` GitHub Wiki home page with a redirect notice pointing to the new Sphinx site and lock the wiki against edits.

---

## 5. Master Execution Checklist

| Status | Phase | Autonomous Deliverable & Gate |
| :---: | :--- | :--- |
| `[ ]` | **Phase 0** | Branch `docs/sphinx-consolidation`, `docs/MIGRATION_NOTES.md`, `docs/AGENT_PROGRESS.md`, `.venv-docs`, `.gitignore` updated. |
| `[ ]` | **Phase 1** | `REopt_API/docs/` scaffold (`requirements.txt`, `conf.py` with `pydata-sphinx-theme`, `versioning.html`, `custom.css`, `index.md`, `Makefile`); `make -C docs html` exits `0`. |
| `[ ]` | **Phase 2** | `export_reopt_jl_schema.jl`, `export_api_schema.py`, `generate_doc_tables.py` built; determinism, drift, and stub tests pass. |
| `[ ]` | **Phase 3** | `reopt-user-manual.pdf` & Wiki migrated to modular MyST `.md`; static tables replaced with `{include}`; `includes/` snippets created; `linkcheck` clean; `migration_raw/` deleted. |
| `[ ]` | **Phase 4** | Print-safe `{only}` guards added; `make -C docs latexpdf` builds `reopt-user-manual.pdf` cleanly. |
| `[ ]` | **Phase 5** | `.github/workflows/docs-pr-check.yml` (Drift Gate) & `.github/workflows/docs-deploy.yml` (GitHub Pages + `sphinx-multiversion` + per-version PDF) added and YAML-validated. |
| `[ ]` | **Phase 6** | `docs/CONTRIBUTING_DOCS.md` & `docs/HUMAN_HANDOFF.md` created; full clean fire drill passes. |

---

## 6. Sources

- [NatLabRockies/REopt_API](https://github.com/NatLabRockies/REopt_API)
- [NatLabRockies/REopt.jl - GitHub](https://github.com/NatLabRockies/REopt.jl)
- [Home · REopt.jl Documentation](https://natlabrockies.github.io/REopt.jl/dev/)
- [The REopt Web Tool User Manual](https://reopt.nlr.gov/tool/reopt-user-manual.pdf)
- [REopt™ API - NLR: Developer Network](https://developer.nlr.gov/docs/energy-optimization/reopt/)
- [SAM Help — SAM Help - GitHub Pages](https://natlabrockies.github.io/SAM/doc/index.html)
- [pydata/pydata-sphinx-theme - GitHub](https://github.com/pydata/pydata-sphinx-theme)
- [Version switcher dropdowns — PyData Theme documentation](https://pydata-sphinx-theme.readthedocs.io/en/stable/user_guide/version-dropdown.html)
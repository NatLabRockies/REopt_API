project = "REopt Documentation"
copyright = "2026, National Laboratory of the Rockies"
author = "REopt Development Team"

extensions = [
    "myst_parser",
    "sphinx_copybutton",
    "sphinx_design",
    "sphinx.ext.mathjax",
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
exclude_patterns = ["includes/**", "_generated/**", "archive/**", "Thumbs.db", ".DS_Store"]

html_theme = "pydata_sphinx_theme"
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_js_files = ["responsive-tables.js"]
html_title = "REopt Documentation"

html_context = {
    "github_user": "NatLabRockies",
    "github_repo": "REopt_API",
    "github_version": "master",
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

html_sidebars = {
    "**": [
        "sidebar-nav-bs",
        "versioning.html",
    ]
}

smv_branch_whitelist = r"^master$"
smv_tag_whitelist = r"^v[0-9]+\.[0-9]+\.[0-9]+$"
smv_remote_whitelist = r"(?!)"
smv_released_pattern = r"^refs/tags/v.*$"
smv_outputdir_format = "{ref.name}"

linkcheck_ignore = []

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


def configure_sidebar(app, pagename, templatename, context, doctree):
    current_version = context.get("current_version")
    if current_version and current_version.is_released:
        context["theme_use_edit_page_button"] = False
    context["reopt_pdf_available"] = app.config.reopt_pdf_available


def setup(app):
    app.add_config_value("reopt_pdf_available", False, "html")
    # Read the page's release status after sphinx-multiversion populates the context.
    app.connect("html-page-context", configure_sidebar, priority=600)

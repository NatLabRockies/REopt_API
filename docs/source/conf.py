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

html_sidebars = {
    "**": [
        "sidebar-nav-bs",
        "versioning.html",
    ]
}

# Earlier release lines predate this scaffold; multiversion also requires conf.py in each ref.
smv_branch_whitelist = r"^main$"
smv_tag_whitelist = r"^v3\.(?:2[5-9]|[3-9]\d|[1-9]\d{2,})\.\d+$"
smv_remote_whitelist = r"^origin$"
smv_released_pattern = r"^refs/tags/v.*$"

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

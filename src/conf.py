# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
project = 'zchen15.github.io'
author = 'Zhewei Chen'
copyright = '2026, Zhewei Chen'
release = '2026'
version = '2026'

# -- General configuration ---------------------------------------------------
extensions = ['myst_parser']

exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store', '.ipynb_checkpoints']

# -- Options for HTML output -------------------------------------------------
html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
html_css_files = [
    'custom.css',
    'css/syntax.css',
    'css/main.css',
]

# Favicon lives in the source directory so Sphinx copies it to the build output
html_favicon = 'favicon.ico'

# -- Options for Sphinx RTD theme -------------------------------------------
html_theme_options = {
    'navigation_depth': 4,
    'collapse_navigation': True,
    'sticky_navigation': True,
    'prev_next_buttons_location': 'bottom',
}
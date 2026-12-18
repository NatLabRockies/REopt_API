PYTHON ?= python
API_PYTHON ?= python
JULIA ?= julia
JULIA_PROJECT ?= ../julia_src
PILOT_JULIA_ARGS ?=
SPHINX = $(PYTHON) -m sphinx
SOURCEDIR = source
BUILDDIR = build

.PHONY: help clean html latexpdf linkcheck test-scaffold test-contract preview-generator test-julia-pilot test-api-pilot-metadata test-api-pilot-validation bootstrap-export check-export-config pilot pilot-compose test-pilot

help:
	@echo "Targets: html | latexpdf | linkcheck | test-scaffold | test-contract | preview-generator | test-julia-pilot | test-api-pilot-metadata | test-api-pilot-validation | bootstrap-export | check-export-config | pilot | pilot-compose | test-pilot | clean"

clean:
	rm -rf $(BUILDDIR)

html:
	$(SPHINX) -W --keep-going -b html $(SOURCEDIR) $(BUILDDIR)/html

latexpdf:
	$(SPHINX) -M latexpdf $(SOURCEDIR) $(BUILDDIR) -W --keep-going

linkcheck:
	$(SPHINX) -W --keep-going -b linkcheck $(SOURCEDIR) $(BUILDDIR)/linkcheck

test-scaffold:
	$(PYTHON) -m unittest discover -s tests -p test_scaffold.py

test-contract:
	$(PYTHON) -c "import sys, unittest; suite = unittest.defaultTestLoader.discover('tests', 'test_contracts.py'); sys.exit(not (suite.countTestCases() and unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful()))"

preview-generator:
	$(SPHINX) -W --keep-going -c $(SOURCEDIR) -D html_theme_options.use_edit_page_button=0 -b html preview $(BUILDDIR)/generator-preview

test-julia-pilot:
	$(JULIA) --startup-file=no --project="$(JULIA_PROJECT)" tests/julia_pilot.jl

test-api-pilot-metadata:
	cd .. && $(PYTHON) -m unittest discover -s docs/tests -p test_api_pilot_metadata.py

test-api-pilot-validation:
	cd .. && $(PYTHON) -m unittest discover -s docs/tests -p test_api_pilot_validation.py

bootstrap-export:
	cd .. && $(PYTHON) -m docs.tools.bootstrap_export

check-export-config:
	cd .. && $(PYTHON) -m docs.tools.bootstrap_export --check-config

pilot:
	cd .. && $(PYTHON) -m docs.tools.run_pilot --api-python "$(API_PYTHON)" --julia "$(JULIA)" --julia-project "$(JULIA_PROJECT)" $(PILOT_JULIA_ARGS)

pilot-compose:
	cd .. && $(PYTHON) -m docs.tools.run_pilot --backend compose

test-pilot:
	cd .. && $(PYTHON) -m unittest discover -s docs/tests -p test_pilot.py

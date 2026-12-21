PYTHON ?= python
API_PYTHON ?= python
JULIA ?= julia
JULIA_PROJECT ?= ../julia_src
PILOT_JULIA_ARGS ?=
SPHINX = $(PYTHON) -m sphinx
SOURCEDIR = source
BUILDDIR = build

.PHONY: help clean html latexpdf linkcheck test-scaffold test-contract preview-generator test-julia-pilot test-api-pilot-metadata test-api-pilot-validation bootstrap-export check-export-config pilot pilot-compose test-pilot inventory-inputs scaffold-topics check-full-api-export check-julia-mapping check-api-handoff preview-api-reference sync-preview check-preview-determinism check-preview-drift
.PHONY: check-reference-coverage check-tracked check-julia-constructor-export stage-reference-schemas stage-reference
.PHONY: sync-docs test-docs check-determinism check-drift

help:
	@echo "Targets: html | latexpdf | linkcheck | test-scaffold | test-contract | preview-generator | test-julia-pilot | test-api-pilot-metadata | test-api-pilot-validation | bootstrap-export | check-export-config | pilot | pilot-compose | test-pilot | inventory-inputs | scaffold-topics | check-full-api-export | check-julia-mapping | check-api-handoff | preview-api-reference | clean"
	@echo "Live draft targets: sync-preview | check-preview-determinism | check-preview-drift | check-reference-coverage"
	@echo "Reference staging check: check-tracked"
	@echo "Partial Julia schema check: check-julia-constructor-export"
	@echo "Stage full schemas against existing live API evidence: stage-reference-schemas"
	@echo "Stage and build a full reference candidate from fresh exporters: stage-reference"
	@echo "Full reference gates: sync-docs | test-docs | check-determinism | check-drift"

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

inventory-inputs:
	cd .. && $(PYTHON) -m docs.tools.inventory_inputs $(INVENTORY_ARGS)

scaffold-topics:
	cd .. && $(PYTHON) -m docs.tools.scaffold_topics

check-full-api-export:
	cd .. && $(PYTHON) -m docs.tools.check_full_api_export

check-julia-mapping:
	cd .. && $(PYTHON) -m docs.tools.check_julia_mapping

preview-api-reference:
	cd .. && $(PYTHON) -m docs.tools.preview_api_reference

check-api-handoff:
	cd .. && $(PYTHON) -m docs.tools.check_api_handoff

sync-preview:
	cd .. && $(PYTHON) -m docs.tools.live_reference_preview sync

check-preview-determinism:
	cd .. && $(PYTHON) -m docs.tools.live_reference_preview determinism

check-preview-drift:
	cd .. && $(PYTHON) -m docs.tools.live_reference_preview drift

check-reference-coverage:
	cd .. && $(PYTHON) -m docs.tools.resolve_verified_defaults

check-tracked:
	cd .. && $(PYTHON) -m docs.tools.check_tracked $(CHECK_TRACKED_ARGS)

check-julia-constructor-export:
	cd .. && $(PYTHON) -m docs.tools.check_julia_constructor_export

stage-reference-schemas:
	cd .. && $(PYTHON) -m docs.tools.check_julia_constructor_export --scope full

stage-reference:
	cd .. && $(PYTHON) -m docs.tools.stage_full_reference

sync-docs:
	cd .. && $(PYTHON) -m docs.tools.sync_docs sync

test-docs: test-contract
	cd .. && $(PYTHON) -m unittest docs.tests.test_pilot docs.tests.test_inventory_inputs docs.tests.test_resolution_coverage docs.tests.test_live_reference_preview docs.tests.test_check_tracked docs.tests.test_sync_docs

check-determinism:
	cd .. && $(PYTHON) -m docs.tools.sync_docs determinism

check-drift:
	cd .. && $(PYTHON) -m docs.tools.sync_docs drift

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

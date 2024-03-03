# vim:ft=make:ts=8:sts=8:sw=8:noet:tw=80:nowrap:list

# My vars: simple
_os := $(shell uname -sr)
_venv := .venv
_python_version := $(shell python -V)

_pkg_repo = pismo/pismo-subnetcalc
_pkg_version := $(shell awk -F" = " '/version/ {print $$2}' src/subnetcalc/__init__.py | tr -d "'")

.DEFAULT_GOAL:= help

################################################################################
.PHONY: help
help:   ## - Default goal: list of targets in Makefile
	@echo
	@echo "  ## OS             [$(_os)]"
	@echo "  ## Python Version [$(_python_version)]"
	@echo "  ## Virtualenv     [$(_venv)]"
	@echo "  ## Pkg Repo       [$(_pkg_repo)]"
	@echo "  ## Pkg Version    [$(_pkg_version)]"
	@echo
#	@grep -E '^[a-zA-Z][a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
#	    | awk 'BEGIN {FS = ":.*?## "}; {printf "  make \033[01;33m%-20s\033[0m %s\n", $$1, $$2}' \
#	    | sort
#	@echo

	@awk '\
	  BEGIN { FS = ":.*##"; printf "\nUsage:\n  make \033[01;33m<target>\033[0m\n" }        \
	  /^##@/                  { printf "\n\033[01;37m  %s   \033[0m\n"   , substr($$0, 5) } \
	  /^[a-zA-Z0-9_-]+:.*?##/ { printf "  \033[01;33m  %-25s\033[0m %s\n", $$1, $$2 }' $(MAKEFILE_LIST)
	@echo

################################################################################
##@ Virtualenv

.PHONY: clean
clean:	## - Cleanup: pycache stuff
	rm -rf .pytest_cache .ipynb_checkpoints
	rm -rf dist/ build/ *.gz *.zip
	rm -rf src/*.egg*
	rm -rf src/*/*.egg*

################################################################################
.PHONY: venv
venv:   ## - virtualenv: create
	virtualenv $(_venv)        && \
	source $(_venv)/bin/activate   && \
	echo pip3 install --upgrade pip

.PHONY: venv-clean
venv-clean: ## - virtualenv: rm
	/bin/rm -rf $(_venv)


################################################################################
.PHONY: pip
pip:    ## - Pip: install from requirements.txt
	pip3 install --upgrade pip && \
	pip3 install -r requirements.txt


.PHONY: pip-dev
pip-dev: ## - Pip: install from requirements-dev.txt
	pip3 install -r requirements-dev.txt


################################################################################
##@ Test
.PHONY: test
test:   ## - Test: pytest
	pytest tests/ -v -l

.PHONY: test-console
test-console: ## - Test: pytest -k console
	pytest tests/ -v -k console -s -l


.PHONY: tests
tests:  ## - Test: pytest most silent
	pytest tests/ --color=no --no-header --no-summary -q


.PHONY: testc
testc:  ## - Test: pytest + coverage
	coverage run --source=subnetcalc -m \
	pytest tests/ && \
	coverage report -m

#	pytest tests/ -v --color=yes --no-header --no-summary -p no:sugar && \

################################################################################
##@ Packaging
.PHONY: pkg
pkg:	## - Pkg: create + install from dist/
	make pkg-dist
	make pkg-dist-install


.PHONY: pkg-dist
pkg-dist: ## - Pkg: create from source in dist/
	python3 ./setup.py sdist

.PHONY: pkg-dist-install
pkg-dist-install: ## - Pkg: install from dist/
	pip3 uninstall -y subnetcalc
	pip3 install dist/subnetcalc-$(_pkg_version).tar.gz
	@echo
	pip3 list | egrep --color subnetcalc -B 50 -A50
	@echo
	subnetcalc -V

.PHONY: pip-editable
pkg-editable: ## - Pip: install as editable
	pip3 install -e .
	@echo
	pip3 list | egrep --color subnetcalc -B 50 -A50
	@echo
	subnetcalc -V

.PHONY: pip-editable-clean
pkg-editable-clean: ## - Pip: uninstall editable
	pip3 uninstall subnetcalc
	@echo
	pip3 list | egrep --color subnetcalc -B 50 -A50



################################################################################
##@ Packaging: Github/private
.PHONY: gh-list
gh-list: ## - Github: gh release: list
	gh release list --repo $(_pkg_repo)

.PHONY: gh-create-latest
gh-create-latest: ## - Github: gh release: create latest
	@echo
	@echo gh release create \
	  --repo $(_pkg_repo) v$(_pkg_version) dist/*-$(_pkg_version).*.gz \
	  --title  \'Version: v$(_pkg_version)\' --notes \'\' \
	  --latest
	@echo


.PHONY: gh-create-prerelease
gh-create-prerelease: ## - Github: gh release: create prerelease
	@echo
	@echo gh release create \
	  --repo $(_pkg_repo) v$(_pkg_version) dist/*-$(_pkg_version).*.gz \
	  --title  \'Version: v$(_pkg_version)\' --notes \'\' \
	  --prerelease
	@echo


.PHONY: gh-delete-release
gh-delete-release: ## - Github: gh release: delete $(_pkg_version)
	@echo
	@echo gh release delete --repo $(_pkg_repo) v$(_pkg_version)
	@echo

################################################################################
##@ Docker
.PHONY: img
img: ## - Docker images
	docker images

.PHONY: img-latest
img-latest: ## - Docker build: latest
	docker build -f Dockerfile.latest -t subnetcalc:latest . ;\
	docker images | head -4 ;\
	docker images | grep latest

.PHONY: img-latest-run
img-latest-run: ## - Docker run: latest
	docker run -ti --rm \
	-v .:/work    \
	--name latest \
	subnetcalc:latest /work/data/example-1.json -w 120 -l

.PHONY: img-beta
img-beta: ## - Docker build: beta
	docker build -f Dockerfile.beta -t subnetcalc:beta . ;\
	docker images | head -4 ;\
	docker images | grep beta

.PHONY: img-beta-run
img-beta-run: ## - Docker run: beta
	docker run -ti --rm \
	-v .:/work  \
	--name beta subnetcalc:beta /bin/bash

.PHONY: img-beta-test
img-beta-test: ## - Docker run: beta + tests
	docker run -ti --rm     \
	-v ./data:/build/data   \
	-v ./tests:/build/tests \
	--name beta subnetcalc:beta make test tests

.PHONY: img-clean
img-clean: ## - Docker rmi: untagged
	docker rmi $$(docker images -f "dangling=true" -q) ;\
	docker images

# vim:ft=make:ts=8:sts=8:sw=8:noet:tw=80:nowrap:list

# My vars: simple
_os := $(shell uname -sr)
_venv := .venv
_python_version := $(shell python -V)

_pkg_repo = pismo/pismo-subnetcalc
#pkg_version := $(shell bin/subnetcalc -V)
_pkg_version := $(shell awk -F" = " '/version/ {print $$2}' src/subnetcalc/__init__.py | tr -d "'")

###
### goals/targets/tasks
### (.PHONY: target is not a file, but a 'task')
###
_goals_std: help clean venv venv-clean test tests clean-all
_goals_pip: pip  pip-dev  pip-editable pip-editable-clean
_goals_pkg: pkg  pkg-list pkg-latest   pkg-prerelease pkg-prerelease-delte
_goals_img: img  img-beta img-beta-run img-latest img-latest-run img-clean
.PHONY: _goals_std _goals_pip _goals_pkg _goals_img tests
.DEFAULT_GOAL:= help


################################################################################
help:   ## - Default goal: list of targets in Makefile
	@echo
	@echo "  ## OS             [$(_os)]"
	@echo "  ## Python Version [$(_python_version)]"
	@echo "  ## Virtualenv     [$(_venv)]"
	@echo "  ## Pkg Repo       [$(_pkg_repo)]"
	@echo "  ## Pkg Version    [$(_pkg_version)]"
	@echo
	@grep -E '^[a-zA-Z][a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	    | awk 'BEGIN {FS = ":.*?## "}; {printf "  make \033[01;33m%-20s\033[0m %s\n", $$1, $$2}' \
	    | sort
	@echo

clean:	## - Cleanup: pycache stuff
	rm -rf .pytest_cache .ipynb_checkpoints
	rm -rf dist/ build/ *.gz *.zip
	rm -rf src/*.egg*
	rm -rf src/*/*.egg*

################################################################################
venv:   ## - virtualenv: create
	virtualenv $(_venv)        && \
	source $(_venv)/bin/activate   && \
	echo pip3 install --upgrade pip

venv-clean: ## - virtualenv: rm
	/bin/rm -rf $(_venv)


################################################################################
pip:    ## - Pip: install from requirements.txt
	pip3 install --upgrade pip && \
	pip3 install -r requirements.txt


pip-dev: ## - Pip: install from requirements-dev.txt
	pip3 install -r requirements-dev.txt


pip-editable: ## - Pip: install editable
	pip3 install -e .

pip-editable-clean: ## - Pip: uninstall editable
	pip3 uninstall subnetcalc


################################################################################
test:   ## - Test: pytest
	pytest tests/ -v -l

test-console: ## - Test: pytest -k console
	pytest tests/ -v -k console -s -l


tests:  ## - Test: pytest most silent
	pytest tests/ --color=no --no-header --no-summary -q


testc:  ## - Test: pytest + coverage
	coverage run --source=subnetcalc -m \
	pytest tests/ && \
	coverage report -m

#	pytest tests/ -v --color=yes --no-header --no-summary -p no:sugar && \

################################################################################
pkg:	## - Pkg: create in dist/
	python setup.py sdist bdist_wheel

pkg-list: ## - Pkg: GitHub/release view
	gh release list --repo $(_pkg_repo)

pkg-latest: ## - Pkg: GitHub/release upload as latest
	gh release create --repo $(_pkg_repo) \
	v$(_pkg_version) dist/*-$(_pkg_version).*.gz \
	--title 'Version: v$(_pkg_version)' --notes '' --latest

pkg-prerelease: ## - Pkg: GitHub/release upload as pre-release
	gh release create --repo $(_pkg_repo) \
	v$(_pkg_version) dist/*-$(_pkg_version).*.gz \
	--title 'Version: v$(_pkg_version)' --notes '' --prerelease

pkg-release-delete: ## - Pkg: GitHub/release: FIX
	@echo
	@echo gh release delete --repo $(_pkg_repo) v$(_pkg_version)
	@echo

################################################################################
img: ## - Docker images
	docker images

img-latest: ## - Docker build: latest
	docker build -f Dockerfile.latest -t subnetcalc:latest . ;\
	docker images | head -4 ;\
	docker images | grep latest

img-latest-run: ## - Docker run: latest
	docker run -ti --rm \
	-v .:/work    \
	--name latest \
	subnetcalc:latest /work/data/example-1.json -w 120 -l

img-beta: ## - Docker build: beta
	docker build -f Dockerfile.beta -t subnetcalc:beta . ;\
	docker images | head -4 ;\
	docker images | grep beta

img-beta-run: ## - Docker run: beta
	docker run -ti --rm \
	-v .:/work  \
	--name beta subnetcalc:beta /bin/bash

img-beta-test: ## - Docker run: beta + tests
	docker run -ti --rm     \
	-v ./data:/build/data   \
	-v ./tests:/build/tests \
	--name beta subnetcalc:beta make test tests

img-clean: ## - Docker rmi: untagged
	docker rmi $$(docker images -f "dangling=true" -q) ;\
	docker images

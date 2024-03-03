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


.PHONY: pkg-build
pkg-build: ## - Pkg: create from source in dist/
	python3 -m build --sdist --no-isolation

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
#	#pip3 install -e .
#	#pip3 --use-pep517 install -e .
#	@echo

	@### https://github.com/pypa/setuptools/issues/3981
	PIP_USE_PEP517=1 pip3 install --editable .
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

.PHONY: img-clean
img-clean: ## - Docker rmi: untagged
	docker rmi $$(docker images -f "dangling=true" -q) ;\
	docker images



.PHONY: img-tst-tag
img-tst-tag: ## - Docker tst from given 'tag'
	docker run -ti --rm -v .:/work --name ${_tag} subnetcalc:${_tag} -f /work/data/example-1.json -w 120 -l
	docker run -ti --rm -v .:/work --name ${_tag} subnetcalc:${_tag} -V


.PHONY: img-alpine-dist
img-alpine-dist: ## - Docker build: tag=alpine-dist: pkg install from dist/
	docker build -f docker/Dockerfile.alpine.dist-install -t subnetcalc:alpine-dist . ;\
	docker images | egrep --color alpine-dist -B5 -A5

.PHONY: img-alpine-dist-tst
img-alpine-dist-tst: ## - Docker:  tst: tag=alpine-dist
	make img-alpine-dist
	_tag=alpine-dist make img-tst-tag


.PHONY: img-alpine-gh
img-alpine-gh: ## - Docker build: tag=alpine-gh: pkg install from gh/release/download
	gh release --repo pismo/pismo-subnetcalc download v$(_pkg_version) --skip-existing
	docker build -f docker/Dockerfile.alpine.gh-install -t subnetcalc:alpine-gh . ;\
	docker images | egrep --color alpine-gh -B5 -A5

.PHONY: img-alpine-gh-tst
img-alpine-gh-tst: ## - Docker:  tst: tag=alpine-gh
	make img-alpine-gh
	_tag=alpine-gh make img-tst-tag



.PHONY: img-entrypoint
img-entrypoint: ## - Docker build: tag=entrypoint
	docker build -f docker/Dockerfile.alpine.as-entrypoint -t subnetcalc:entrypoint . ;\
	docker images | grep entrypoint

.PHONY: img-entrypoint-tst
img-entrypoint-tst: ## - Docker:  tst: tag=entrypoint
	make img-entrypoint
	_tag=entrypoint make img-tst-tag


.PHONY: img-dev
img-beta: ## - Docker build: beta
	docker build -f docker/Dockerfile.dev.from-python -t subnetcalc:dev . ;\
	docker images | grep beta

.PHONY: img-dev-run
img-beta-run: ## - Docker run:   beta
	docker run -ti --rm -v .:/work --name dev subnetcalc:beta /bin/bash


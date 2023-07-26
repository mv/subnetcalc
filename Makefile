# vim:ft=make:ts=8:sts=8:sw=8:noet:tw=80:nowrap:list

# My vars: simple
_os := $(shell uname -sr)
_venv := .venv
_python_version := $(shell python -V)


###
### targets/tasks
### (.PHONY: target is not a file, but a 'task')
###
.DEFAULT_GOAL:= help
.PHONY: help clean venv venv-clean req req-dev test tests

help:   ## - Default goal: list of targets in Makefile
	@echo
	@echo "  ## OS: [$(_os)]"
	@echo "  ## Virtualenv: [$(_venv)]"
	@echo "  ## Python Version: [$(_python_version)]"
	@echo
	@grep -E '^[a-zA-Z][a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	    | awk 'BEGIN {FS = ":.*?## "}; {printf "  make \033[01;33m%-10s\033[0m %s\n", $$1, $$2}' \
	    | sort
	@echo

clean:	## - Cleanup: pycache stuff
	find . -type d -name __py*cache__ -exec rm -rf {} \; 2>/dev/null
	find . -type f | egrep -i '.pyc|.pyb' | xargs rm
	rm -rf .pytest_cache
	rm -rf .ipynb_checkpoints
	rm -rf dist/*


venv:   ## - Create virtualenv
	virtualenv $(_venv)        && \
	source $(_venv)/bin/activate   && \
	pip3 install --upgrade pip

venv-clean: ## - Clean: rm virtualenv
	/bin/rm -rf $(_venv)


req:    ## - Pip install from requirements.txt
	. $(_venv)/bin/activate              && \
	pip3 install -r requirements.txt


req-dev: ## - Pip install from requirements-dev.txt
	. $(_venv)/bin/activate              && \
	pip3 install -r requirements-dev.txt


test:   ## - Test: pytest
	coverage run --source=subnetcalc -m \
	  pytest tests/ -v --color=yes --no-header --no-summary -p no:sugar && \
	coverage report -m


tests:  ## - Test: pytest most silent
	pytest tests/ --color=no --no-header --no-summary


#pkg:	## - Package dist: create in dist/
#	python setup.py sdist bdist_wheel
#
#pkg-upload-test: ##  - PyPI: upload to Test
#	twine upload --repository testpypi dist/*
#
#pkg-upload-pypi: ##  - PyPI: upload
#	twine upload --repository pypi dist/*

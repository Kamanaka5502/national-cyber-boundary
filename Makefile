PYTHON=python

.PHONY: clean test build proof

clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete
	rm -rf .pytest_cache build dist *.egg-info

test:
	$(PYTHON) -m pytest -q

build:
	$(PYTHON) -m pip wheel . -w dist --no-deps --no-build-isolation

proof:
	$(PYTHON) -m veritas_aegis_cyber.validate_release
	$(PYTHON) -m veritas_aegis_cyber.proof_pack

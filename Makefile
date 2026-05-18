VENV := .venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

.PHONY: setup run clean

setup:
	python3 -m venv $(VENV)
	$(PIP) install --upgrade pip -q
	$(PIP) install -r requirements.txt

run:
	$(PYTHON) -m up2sat $(filter-out $@,$(MAKECMDGOALS))

clean:
	rm -rf $(VENV) __pycache__ up2sat/__pycache__ \
		up2sat/core/__pycache__ up2sat/services/__pycache__ up2sat/ui/__pycache__

# evita erro quando o alvo é o nome do satélite (ex: make run ISS)
%:
	@:

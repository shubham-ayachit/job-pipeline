.PHONY: install install-dev run capture lint format typecheck test docker-build docker-run clean

VENV := .venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

install:
	python3 -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -e .

install-dev:
	python3 -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -e ".[dev]"

run:
	$(PYTHON) orchestrator.py

capture:
	$(PYTHON) -m ingest.manual_capture

lint:
	$(VENV)/bin/ruff check .

format:
	$(VENV)/bin/ruff format .

typecheck:
	$(VENV)/bin/mypy .

test:
	$(VENV)/bin/pytest

docker-build:
	docker build -t job-pipeline:latest .

# Mounts config/ and .env from the host so secrets and per-machine settings
# never get baked into the image.
docker-run:
	docker run --rm \
		--env-file .env \
		-v $(PWD)/config:/app/config \
		job-pipeline:latest

clean:
	rm -rf $(VENV) .pytest_cache .ruff_cache
	find . -type d -name __pycache__ -exec rm -rf {} +

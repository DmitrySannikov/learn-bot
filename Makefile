.DEFAULT_GOAL := help
PYTHON        := .venv/bin/python
PIP           := .venv/bin/pip

.PHONY: help venv install install-dev run test lint format typecheck check pre-commit-install pre-commit clean

help:
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

venv: ## Create virtual environment
	python3 -m venv .venv

install: ## Install production dependencies
	$(PIP) install -r requirements.txt

install-dev: ## Install all dependencies (prod + dev)
	$(PIP) install -r requirements.txt -r requirements-dev.txt

run: ## Run the bot
	$(PYTHON) bot.py

test: ## Run tests
	$(PYTHON) -m pytest

lint: ## Lint with ruff (auto-fix)
	$(PYTHON) -m ruff check --fix .

format: ## Format with ruff
	$(PYTHON) -m ruff format .

typecheck: ## Type-check with mypy
	$(PYTHON) -m mypy .

check: lint format typecheck ## Run lint + format + typecheck

pre-commit-install: ## Install pre-commit hooks
	$(PYTHON) -m pre_commit install

pre-commit: ## Run pre-commit on all files
	$(PYTHON) -m pre_commit run --all-files

clean: ## Remove cache files
	find . -type d -name '__pycache__' -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name '.pytest_cache' -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name '.ruff_cache'   -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name '.mypy_cache'   -exec rm -rf {} + 2>/dev/null || true
	find . -name '*.pyc' -delete 2>/dev/null || true

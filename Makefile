.PHONY: setup test lint format typecheck verify build demo api compose-up compose-down clean

setup:
	python -m pip install --upgrade pip
	pip install -e ".[dev]"

test:
	pytest

lint:
	ruff check .

format:
	ruff format .
	ruff check --fix .

typecheck:
	mypy src tests

verify:
	python scripts/validate_repo.py
	ruff check .
	mypy src tests
	pytest

build:
	./scripts/build_release.sh

demo:
	alarium demo

api:
	alarium api --reload

compose-up:
	docker compose up --build

compose-down:
	docker compose down -v

clean:
	rm -rf .pytest_cache .mypy_cache .ruff_cache .coverage htmlcov dist build
	find . -type d -name __pycache__ -prune -exec rm -rf {} +

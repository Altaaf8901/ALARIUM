.PHONY: setup test test-postgres lint format typecheck verify build demo api compose-up compose-down clean

setup:
	python -m pip install --upgrade pip
	pip install -e ".[dev,postgres]"

test:
	pytest

test-postgres:
	@test -n "$$ALARIUM_TEST_DATABASE_URL" || \
		(echo "ALARIUM_TEST_DATABASE_URL is required" >&2; exit 1)
	pytest --no-cov -m postgres tests/integration/test_postgres_ledger.py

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

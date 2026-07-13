.PHONY: setup test test-postgres lint format typecheck verify security build demo api compose-up compose-down clean

setup:
	python -m pip install --upgrade pip
	pip install -e ".[dev,postgres]"

test:
	pytest

test-postgres:
	@test -n "$$ALARIUM_TEST_DATABASE_URL" || \
		(echo "ALARIUM_TEST_DATABASE_URL is required" >&2; exit 1)
	pytest --no-cov -m postgres tests/integration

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

security:
	python scripts/validate_repo.py
	docker run --rm \
		--user "$$(id -u):$$(id -g)" \
		--volume "$(CURDIR):/repo:ro" \
		--workdir /repo \
		ghcr.io/gitleaks/gitleaks:v8.30.1 \
		git \
		--config /repo/.gitleaks.toml \
		--redact=100 \
		--no-banner \
		--no-color \
		--log-level error \
		--log-opts="--all" \
		/repo
	@audit_requirements="$$(mktemp)" && \
		trap 'rm -f "$$audit_requirements"' 0 && \
		python -m pip freeze --exclude-editable > "$$audit_requirements" && \
		python -m pip_audit \
			--requirement "$$audit_requirements" \
			--no-deps \
			--disable-pip \
			--strict \
			--progress-spinner off \
			--format columns \
			--desc off \
			--aliases off \
			--vulnerability-service pypi \
			--output -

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

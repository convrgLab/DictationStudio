PY=python3

setup:
	uv venv .venv
	. .venv/bin/activate && uv pip install -r requirements.txt
	cp env.example .env || true
	@echo "➡ Activate: . .venv/bin/activate"

run:
	. .venv/bin/activate && uvicorn apps.api.main:app --reload --host 0.0.0.0 --port 8000

migrate:
	. .venv/bin/activate && alembic upgrade head

revision:
	. .venv/bin/activate && alembic revision --autogenerate -m "$(name)"

seed:
	. .venv/bin/activate && $(PY) apps/api/seeds/seed_demo.py

test:
	. .venv/bin/activate && pytest -q --disable-warnings

test-api:
	. .venv/bin/activate && pytest apps/api/tests/ -v --cov=apps.api --cov-report=term-missing

test-web:
	cd apps/web && npm test

test-e2e:
	cd apps/web && npm run e2e

cov:
	. .venv/bin/activate && pytest --cov=apps/api --cov-report=html --cov-report=term-missing

lint:
	@echo "Add ruff/black if desired"

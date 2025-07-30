PHONY: run db-init db-migrate db-upgrade documentation format lint check

run:
	@uv run flask run

db-init:
	@uv run flask db init

db-migrate:
	@uv run flask db migrate

db-upgrade:
	@uv run flask db upgrade

documentation:
	@uv run flask openapi write --format=json docs/openapi.json

format:
	uv run ruff format .

lint:
	uv run ruff check --fix .

check: format lint
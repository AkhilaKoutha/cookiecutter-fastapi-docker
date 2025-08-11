.PHONY: setup lint type test run docker-build docker-run

setup:
	python -m venv .venv && \
	. .venv/bin/activate && \
	pip install -r requirements-dev.txt && \
	pre-commit install

lint:
	ruff check . && ruff format --check .

type:
	mypy src

test:
	pytest

run:
	uvicorn {{ cookiecutter.package_name }}.main:app --reload --host 0.0.0.0 --port 8000

docker-build:
	docker build -t {{ cookiecutter.project_slug }}:dev .

docker-run:
	docker run --rm -p 8000:8000 --env-file .env {{ cookiecutter.project_slug }}:devs
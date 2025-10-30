.PHONY: help install test lint format docker-build docker-up

help:
	@echo "Available commands:"
	@echo "  install     Install dependencies"
	@echo "  test        Run tests"
	@echo "  lint        Run linting"
	@echo "  format      Format code"
	@echo "  docker-up   Start development environment"

install:
	pip install -r requirements.txt
	pre-commit install

test:
	pytest --cov=src --cov-report=html

lint:
	black --check src/
	isort --check-only src/
	flake8 src/
	mypy src/

format:
	black src/
	isort src/

docker-build:
	docker-compose build

docker-up:
	docker-compose up -d

migrate:
	python src/manage.py migrate

superuser:
	python src/manage.py createsuperuser

shell:
	python src/manage.py shell_plus

.PHONY: install test run build up down logs

install:
	pip install -r app/requirements.txt pytest flake8

test:
	pytest -v

run:
	python app/app.py

build:
	docker build -t devops-starter .

up:
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f

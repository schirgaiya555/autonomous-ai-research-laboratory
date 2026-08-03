SHELL := /usr/bin/env bash

.PHONY: help init dev build up down shell lint fmt test

help:
	@echo "Available targets:"
	@echo "  init      - initialize development environment"
	@echo "  dev       - initialize and start development containers"
	@echo "  build     - build Docker images"
	@echo "  up        - start development containers"
	@echo "  down      - stop development containers"
	@echo "  shell     - open shell in app container"
	@echo "  lint      - run code linters"
	@echo "  fmt       - format code"
	@echo "  test      - run tests"

init:
	@echo "Copy .env.example to .env if needed"
	@[ -f .env ] || cp .env.example .env
	@echo "Development environment initialized."

dev: init up
	@echo "Development environment is running."

build:
	docker compose build

up:
	docker compose up -d

down:
	docker compose down

shell:
	docker compose exec app bash

lint:
	@echo "No lint rules configured yet."

fmt:
	@echo "No format rules configured yet."

test:
	@echo "No tests configured yet."

set dotenv-load

app_name := "template"

[private]
default: help

help:
    just --list --justfile {{justfile()}}

init:
    -cp --no-clobber resources/config.yaml.example resources/config.yaml

##########
# Python
##########

fmt:
    pipenv run ruff format src/

lint:
    pipenv run ruff check --fix src/

run:
    pipenv run fastapi ./src/main_http.py

test:
    pipenv run pytest --cov=src --cov-report=term-missing --cov-report=html

##########
# dbmate
##########
main_db_migrations := "resources/database/migrations"
main_db_schema := "resources/database/schema.sql"

db action:
    dbmate -u postgres://developer:secretpassword@localhost:5431/hotel_service?sslmode=disable -d {{main_db_migrations}} -s {{main_db_schema}} {{action}}

new-migration name:
    dbmate -d {{ main_db_migrations }} new {{ name }}


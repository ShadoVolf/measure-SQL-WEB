---
title: "Шаг 1. Каркас репозитория, линтеры и CI"
labels: [фаза-0, инфраструктура, тесты]
milestone: "Фаза 0 — Инфраструктура и данные"
---

## Цель

Создать в measure-SQL-WEB каркас проекта по структуре из PLAN.md §3.3,
настроить линтеры, типизацию и CI, чтобы все последующие шаги писались в
готовые инструменты с первого коммита.

## Задачи

- [ ] Создать структуру каталогов: `app/{core,db,api,services}`, `static/`,
      `templates_pdf/`, `fonts/`, `tests/{unit,api,integration,golden,e2e,fixtures,load}`,
      `docs/`, `scripts/`, `.github/workflows/`
- [ ] `pyproject.toml`: ruff (line-length 100, isort), mypy (strict для
      `app/services/measure/`, базовый для остального), конфиг pytest
- [ ] `requirements.txt`: fastapi, uvicorn[standard], sqlalchemy>=2.0,
      pymysql, cryptography, reportlab, pymupdf, qrcode, openpyxl,
      matplotlib, psutil, jinja2
- [ ] `requirements-dev.txt`: pytest, pytest-asyncio, httpx, coverage,
      playwright, ruff, mypy, aiomysql
- [ ] `.env.example` (все ключи из PLAN.md: DB_URL coordinator, WEB_UI_*,
      FTP_*, SMTP_*, ALERT_*) + `app/core/config.py` — загрузчик по образцу
      RoketBot (`config.py`), значения по умолчанию, валидация
- [ ] `Dockerfile` (python:3.12-slim) + `docker-compose.yml` (web + mysql:8)
      + `docker-compose.test.yml` (mysql-test со схемой)
- [ ] `.github/workflows/ci.yml`: матрица python 3.12; этапы
      lint → mypy → pytest (unit+api+sqlite-integration) → coverage
      (upload artifact); отдельные jobs `integration` (mysql service
      container) и `e2e` (playwright, пока `allow-failure: false` со
      smoke-заглушкой)
- [ ] Скелет `app/factory.py` (пустой `create_app()`) и
      `app/main.py` (заготовка точки входа)
- [ ] Скопировать документацию PLAN.md, docs/TRACEABILITY.md, docs/TESTING.md
      из комплекта поставки плана в репозиторий

## Тесты (обязательные)

- [ ] Smoke-тест `tests/unit/test_app_import.py`: `create_app()` возвращает
      FastAPI-приложение без исключений
- [ ] Тест конфигурации: `config.py` читает `.env.example`, применяет
      дефолты, падает с понятной ошибкой на невалидном `DB_URL`
- [ ] CI зелёный на пустом каркасе; artifact coverage публикуется

## Критерии приёмки

- `docker compose up` поднимает web+mysql; `pytest -q` проходит; `ruff check .`
  и `mypy app` без ошибок; CI работает на PR.

## Источник в оригинале

- RoketBot: `requirements.txt`, `Dockerfile`, `main.py`, `config.py`
- План: PLAN.md §3.3 (структура), §6 (тесты), docs/TESTING.md §6

---
title: "Шаг 3. FastAPI-каркас приложения (по образцу RoketBot)"
labels: [фаза-1, backend, тесты]
milestone: "Фаза 1 — Каркас веб-приложения"
---

## Цель

Рабочий FastAPI-каркас по архитектуре `webapp.py` RoketBot: фабрика приложения,
middleware-авторизация, статика, health-версия, обработка сигналов, обёртка
фоновых задач.

## Задачи

- [ ] `app/factory.py`: `create_app() → FastAPI` (title "MeasureSQL Web",
      version из `app/VERSION`), CORS выключен (интранет), обработчики
      исключений с единым форматом `{"detail": ...}`
- [ ] `app/main.py`: запуск uvicorn в главном потоке, SIGINT/SIGTERM
      (проксирование в `server.handle_exit`), CLI-флаги `--web-host`,
      `--web-port`, `--no-web-ui`, `--check` (диагностика БД/FTP/SMTP) —
      как `main.py` RoketBot
- [ ] Middleware-авторизация по образцу RoketBot: `PUBLIC_GET_API`
      (на старте: `/api/health`, `/api/version`), `/static` и `/api/auth`
      публичны; остальное — 401 без сессии (полную авторизацию даёт шаг 5,
      здесь — каркас с заглушкой `get_session()`)
- [ ] `GET /api/health` → `{ok, version, db}`: версия из таблицы `Version`
      (Program_ID=9, как контроль версии оригинала), доступность БД
- [ ] `GET /api/version` и `GET /api/auth/me` (заглушка режима входа)
- [ ] Раздача статики `app.mount("/static", StaticFiles(...))`, редирект
      `/` → `/static/index.html`
- [ ] Хелпер `run_blocking(fn)` = `asyncio.to_thread` для долгих операций
      (обработка партий) — паттерн RoketBot
- [ ] Заготовки роутеров по областям (пустые, с тегами): `lots`, `specs`,
      `numbers`, `measure`, `results`, `protocols`, `special`, `archive`,
      `graphs`, `options`, `admin`, `auth`, `logs`, `ws`
- [ ] Структурированное логирование (logging → в будущий ring buffer шага 6)

## Тесты (обязательные)

- [ ] `tests/api/test_health.py`: 200 с телом `{ok, version, db}`;
      при отключённой БД — 503 c `{"detail": ...}`
- [ ] Middleware: защищённый маршрут без сессии → 401; `/static/*` и
      `/api/health` доступны без сессии
- [ ] Тест редиректа `/` → `/static/index.html` (307)
- [ ] Тест `--check` (вызовом функции диагностики): все проверки возвращают
      структурированный результат
- [ ] Тест обработчиков исключений: HTTPException и непойманное исключение
      дают единый формат JSON

## Критерии приёмки

`uvicorn app.main:app` стартует, `GET /api/health` отвечает версией из БД,
статика отдаётся, все маршруты отвечают 401/200 согласно политике.

## Источник в оригинале

- RoketBot: `webapp.py` (create_app, middleware, маршруты, StaticFiles,
  asyncio.to_thread), `main.py` (запуск, сигналы, `--check`)
- MeasureSQL: таблица `Version` (md5-контроль) → `/api/health`

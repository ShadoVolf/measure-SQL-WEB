---
title: "Шаг 6. Живые логи, WebSocket и прогресс обработки"
labels: [фаза-1, backend, frontend, тесты]
milestone: "Фаза 1 — Каркас веб-приложения"
---

## Цель

Транспорт событий сервер → браузер: живой журнал (как RoketBot) и ход
обработки партий (замена VrProgressBar/VrMatrix/Main-статусов).

## Задачи

- [ ] `app/core/log_service.py`: кольцевой буфер `deque(maxlen=1000)`,
      записи `{id, ts (ISO, локальная зона), level, source, message
      (≤4000)}`, `RingBufferHandler` на root-логгер, `append_log`,
      `clear_logs` (broadcast `logs:cleared`)
- [ ] `app/api/ws.py`: WebSocket `/ws`; авторизация до `accept()`
      (нет cookie → close 1008); множество клиентов `_ws_clients`;
      `_broadcast(event_type, payload)`; фоновые задачи в `_bg_tasks`
      (strong refs)
- [ ] События по образцу RoketBot: `init` (стартовый пакет: статус +
      300 последних логов), `log:entry`, `logs:cleared`, `telemetry:tick`
      (каждые 2 с: psutil CPU/RSS, фолбэк /proc), `status` (строка состояния
      конвейера: аналог VrMatrix — «Спецификация … / МСК … / Установка …»),
      `progress` `{step, percent, current, total}` (замена VrProgressBar),
      `led` `{name: spc|file|numbers|finish|print, state}` (зажигание LED)
- [ ] Фронтенд панели «Логи»: `.log-line` с `.ts/.lvl/.src/.msg`, фильтры
      уровней, поиск, чекбокс «Живой поток», индикатор WS-состояния,
      автоскролл «около низа», обрезка буфера 500, рендер ≤ 800 строк
- [ ] `app.js`: `wsConnect()` с backoff-реконнектом (до 15 попыток,
      max 10 c), `startPolling()` фолбэк 5 c (для гостей — только
      публичные данные), `handleEvent(type, payload)` — switch по всем
      событиям
- [ ] Фронтенд «Обзор»: подписка на `progress` (CSS-прогрессбар), `led`
      (LED-конвейер), `status` (строка статуса)
- [ ] Хелпер сервисов: `emit_progress(session_id, …)` — потокобезопасный
      мост из `asyncio.to_thread`-обработки в event loop
      (`loop.call_soon_threadsafe`)

## Тесты (обязательные)

- [ ] Unit: буфер обрезается до 1000; формат записи; маскирование
      секретов в сообщениях
- [ ] API: WS-клиент без cookie → close 1008; с cookie → получает `init`
- [ ] API: два WS-клиента получают `log:entry` одновременно; `logs:cleared`
      приходит обоим
- [ ] API: `telemetry:tick` приходит с периодом 2 с (проверить 2 тика);
      без psutil — данные из /proc
- [ ] Интеграционный: долгая задача (`run_blocking`) шлёт `progress`
      монотонно 0→100, WS-клиент получает все события по порядку
- [ ] Playwright: панель «Логи» показывает строки, фильтр по уровню
      работает, фолбэк на поллинг при закрытии WS (проверить индикатор)

## Критерии приёмки

Логи видны в реальном времени у нескольких клиентов; при разрыве WS фронтенд
переживает на поллинг; прогресс обработки отображается на «Обзоре».

## Источник в оригинале

- RoketBot: `webapp.py` (ws_endpoint, _broadcast, _bg_tasks),
  `bot_manager.py` (ring buffer, RingBufferHandler), `app.js` (wsConnect,
  handleEvent, поллинг-фолбэк)
- MeasureSQL: VrProgressBar (WorkProgress), VrMatrix (статус), LED-этапы

# Индекс issues

Файлы обрабатываются скриптом `scripts/create_issues.py` **по порядку имён**
(`01-…` → `39-…`); в пустом репозитории номер issue совпадает с номером
шага плана PLAN.md. Формат каждого файла: frontmatter
(`title`, `labels`, `milestone`) + блоки «Цель», «Задачи» (чекбоксы),
«Тесты», «Критерии приёмки», «Источник в оригинале».

| Файл | Шаг | Issue | Название |
| --- | --- | --- | --- |
| [01-repo-ci.md](01-repo-ci.md) | 1 | #1 | Каркас репозитория, линтеры и CI |
| [02-db-models.md](02-db-models.md) | 2 | #2 | Модели БД coordinator и слой доступа |
| [03-fastapi-core.md](03-fastapi-core.md) | 3 | #3 | FastAPI-каркас приложения |
| [04-frontend-core.md](04-frontend-core.md) | 4 | #4 | Фронтенд-каркас: тёмная тема и вкладки |
| [05-auth-roles.md](05-auth-roles.md) | 5 | #5 | Авторизация, роли и сессии |
| [06-logs-ws-progress.md](06-logs-ws-progress.md) | 6 | #6 | Живые логи, WebSocket и прогресс |
| [07-spec-list.md](07-spec-list.md) | 7 | #7 | Список спецификаций и поиск |
| [08-spec-editor.md](08-spec-editor.md) | 8 | #8 | Редактор спецификации (Spcdetail) |
| [09-spec-more.md](09-spec-more.md) | 9 | #9 | Доп. данные спецификации (SpcMore, SpcMore_1) |
| [10-spec-options-norms.md](10-spec-options-norms.md) | 10 | #10 | Опции, нормы ФШ, техзапас, допуски |
| [11-temperatures-config.md](11-temperatures-config.md) | 11 | #11 | Температурные профили и конфиг установки |
| [12-lots-fileselect.md](12-lots-fileselect.md) | 12 | #12 | Партии psi и выбор файла измерения |
| [13-dataview.md](13-dataview.md) | 13 | #13 | Просмотр данных файла (dataview) |
| [14-numbers.md](14-numbers.md) | 14 | #14 | Номера резонаторов |
| [15-msk-binding.md](15-msk-binding.md) | 15 | #15 | Привязка МСК, штрих-коды, marker |
| [16-mathlib.md](16-mathlib.md) | 16 | #16 | Математическая библиотека (MathLib → Python) |
| [17-saunders.md](17-saunders.md) | 17 | #17 | Обработка Saunders |
| [18-transat.md](18-transat.md) | 18 | #18 | Обработка Transat |
| [19-kh7700.md](19-kh7700.md) | 19 | #19 | Обработка KH7700 |
| [20-finalize.md](20-finalize.md) | 20 | #20 | Запись результатов и статусов партии |
| [21-results-grid.md](21-results-grid.md) | 21 | #21 | Экран результатов |
| [22-stats-cpk.md](22-stats-cpk.md) | 22 | #22 | Статистика параметров (CPK) |
| [23-export-notify.md](23-export-notify.md) | 23 | #23 | Экспорт Excel, журнал, FTP/e-mail |
| [24-pdf-engine.md](24-pdf-engine.md) | 24 | #24 | PDF-движок протоколов |
| [25-protocol-print.md](25-protocol-print.md) | 25 | #25 | Печать протоколов |
| [26-razbrakovka.md](26-razbrakovka.md) | 26 | #26 | Разбраковка |
| [27-protocols-rest.md](27-protocols-rest.md) | 27 | #27 | Построение, архив и подбор протоколов |
| [28-rework-merge.md](28-rework-merge.md) | 28 | #28 | Перемер и совмещение замеров |
| [29-manual-excel-import.md](29-manual-excel-import.md) | 29 | #29 | Ручная запись и импорт из Excel |
| [30-aging.md](30-aging.md) | 30 | #30 | Старение (до 5 замеров) |
| [31-phase-noise.md](31-phase-noise.md) | 31 | #31 | Фазовые шумы |
| [32-pairing.md](32-pairing.md) | 32 | #32 | Подбор пар резонаторов |
| [33-archive.md](33-archive.md) | 33 | #33 | Архив измерений |
| [34-graphs.md](34-graphs.md) | 34 | #34 | Графики параметров от температуры |
| [35-thermo-etalon.md](35-thermo-etalon.md) | 35 | #35 | Термодатчики и эталон |
| [36-options-admin.md](36-options-admin.md) | 36 | #36 | Опции программы и панель администратора |
| [37-traceability-audit.md](37-traceability-audit.md) | 37 | #37 | Трассировочная матрица и аудит полноты |
| [38-e2e-coverage.md](38-e2e-coverage.md) | 38 | #38 | E2E-тесты и порог покрытия в CI |
| [39-deploy-switch.md](39-deploy-switch.md) | 39 | #39 | Миграция, развёртывание и переключение |

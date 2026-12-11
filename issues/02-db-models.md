---
title: "Шаг 2. Модели БД coordinator и слой доступа"
labels: [фаза-0, бд, тесты]
milestone: "Фаза 0 — Инфраструктура и данные"
---

## Цель

Полные SQLAlchemy-модели **всех** таблиц, которые читает/пишет оригинальный
MeasureSQL (база `coordinator`), плюс переработка механизма per-user
временных таблиц на session-ориентированные рабочие таблицы.

## Задачи

- [ ] Модели основных таблиц: `psi`, `psidata`, `psidatatemp`,
      `specification`, `numberall`, `пользователи`, `programs_options`,
      `psi_measure_parameters` (parameters), `print_data`, `print_files`,
      `print_protokol_types`, `protokoltype`, `msk_rk`, `nomeklatura_rk`,
      `nomeklatura_rk_psi`, `msk_join`, `marker`, `markertext`,
      `psi_journal`, `psi_measure_protokol_id`, `psi_protokol_archive`
- [ ] Модели справочников: `resonatorType_RQ`, `resonatortype`,
      `resonatorType_RK`, `korpus`, `dopuski`, `tu_parameters`,
      `temperatureprofile`, `profiledata`, `nominal`, `factory_name`,
      `psi_codificator`, `machines`, `machine_chambers`, `measuremode`,
      `tch_measure_type`, `spc_approx_type`, `spc_interval_type`,
      `spc_variant(_data)`, `spc_auto_norm_parameters`, `fnastrnorm`,
      `fnorm`, `fnNorm`, `rnorm`, `osm_solve`
- [ ] Модели файловых таблиц установок: Saunders (`saunders`: crystal/setup/
      configuration/headers/post-process структуры), Transat (`transat`,
      `transat_temp`), KH7700 (`kh7700`/XTALROW)
- [ ] Модели специальных областей: `old`, `Old_ID`, `Phaze_Noise`,
      `phase_noise_proverka`, `psi_par_id`, `psi_par_data(_temp/_2)`,
      `psi_statistika`, `psi_stat_1`, `psi_measure_id`,
      `psi_measure_old_id`, `psi_number_id`, `phaze_noise_id`,
      `psi_data_TCH_graphics`, `termo`, `termo_datchik`,
      `termo_datchik_data`, `ReportExport`, `Oversight`, `Email`,
      `Version`, `LOG_Measure_Start`
- [ ] Перечислить колонки каждой модели по DFM/SQL оригинала (сверка —
      автогенерируемый отчёт `scripts/check_schema.py` против дампа
      information_schema прод-БД; расхождения фиксируются в этом issue)
- [ ] **Решение по рабочему состоянию сессии**: per-user MEMORY-таблицы
      оригинала (`crystal_data_<ID>`, `setup_data_<ID>`, `configuration_<ID>`,
      `setup_file_headers_<ID>`, `post_process_data_<ID>`,
      `transat_temp_<ID>`, `transatconfig_<ID>`, `numbercurrent_<ID>`,
      `lianoz_new_<ID>`, `psi_stat_<ID>`) → те же по структуре таблицы
      с колонкой `session_id` + TTL-очистка (cron/задача); DDL в
      `app/db/working_tables.py`
- [ ] `app/db/session.py`: engine из `DB_URL`, пул, `get_db()`-dependency,
      транзакционная обёртка для финальной записи результатов
- [ ] Подключение к MySQL с utf8mb4; конвертация cp1251-legacy при чтении
      старых строк (проверить на реальных данных)
- [ ] Скрипт `scripts/make_schema_sql.py` — генерация DDL для миграций

## Тесты (обязательные)

- [ ] Roundtrip: создать → прочитать → изменить → удалить запись каждой
      модели (SQLite in-memory; параметризованный тест по списку моделей)
- [ ] Интеграционные (MySQL): создание всех рабочих таблиц сессии, TTL-очистка
      удаляет только свою сессию
- [ ] Тест на кириллицу: запись/чтение `пользователи`, `specification`
      с русскими названиями без порчи
- [ ] `scripts/check_schema.py` на тестовой схеме — 0 расхождений с матрицей

## Критерии приёмки

Список моделей соответствует полному перечню из docs/TRACEABILITY.md §2 и
Data.cpp/data1.cpp; schema-чек проходит; миграция разворачивается на чистую
MySQL «с нуля».

## Источник в оригинале

- `Data.cpp/.dfm` (63 TMyQuery, 35 TMyScript, 9 TMyTable), `data1.cpp`,
  `data2.cpp`, `TempData.cpp`, `archive.cpp`, `Protokol_Data.cpp`,
  `Data_RQ.cpp`, `New_Data4.cpp`, `Data_MeasureModule.cpp`

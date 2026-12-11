---
title: "Шаг 12. Партии psi и выбор файла измерения"
labels: [фаза-3, backend, frontend, тесты]
milestone: "Фаза 3 — Партии, файлы, номера, МСК"
---

## Цель

Вкладка «Партии»: список партий `psi`, выбор IP установки, «Set» —
копирование файловых данных Saunders/Transat/KH7700 в рабочие таблицы
сессии (аналог FileSelect).

## Задачи

- [ ] `GET /api/lots` — партии со статусами «Передано»/«Сдано» (грид
      формы FileSelect: MSK, Nominal, Name, Begin, End, Number, Type,
      Status, Good/Bad/Anomal/Nezamer/atall, transatN, File1, Position,
      Spc1, DateEnd/TimeEnd, Operator, Measure_ID), фильтры статуса
- [ ] `GET /api/machines` — список установок (IP, Type, Serial_N, Name,
      M_Type, PoverKa) для комбобокса IP (как edtMachine оригинала)
- [ ] Определение MachineType по партии/установке: Saunders / Transat /
      KH7700
- [ ] `POST /api/lots/{id}/set` — копирование данных файла по File_ID в
      рабочие таблицы сессии (`session_id`-таблицы шага 2):
      Saunders — `crystal_data`, `setup_data`, `configuration`,
      `setup_file_headers`, `post_process_data`; Transat —
      `transat_temp`, `transatconfig`; KH7700 — таблицы XTALROW
      (конфигурация колец/позиций)
- [ ] Фоновое копирование с WS-прогрессом (большие файлы), защита от
      повторного Set в одной сессии (как оригинал)
- [ ] LED «Файл» на «Обзоре»; строка статуса (партия/установка/файл)
- [ ] После Set — доступность просмотра данных (шаг 13) и ввода номеров
      (шаг 14)
- [ ] Очистка рабочих таблиц при закрытии сессии/TTL (аналог DROP
      per-user таблиц при выходе)

## Тесты (обязательные)

- [ ] API: список партий с фильтрами по статусу; сортировка по дате
- [ ] Интеграционный (MySQL, golden-дампы): Set Saunders-партии — все 5
      рабочих таблиц заполнены и **посодержательно** равны дампам оригинала
      (после его процедуры Set); то же для Transat (2 таблицы) и KH7700
- [ ] API: Set для чужой/несуществующей партии → 404; повторный Set в
      активной сессии → 409
- [ ] Интеграционный: две параллельные сессии — Set разных партий не
      пересекаются (разные session_id)
- [ ] API: 403 для просмотрщика
- [ ] Playwright: выбор партии и IP, Set с прогрессом, LED «Файл» зажигается

## Критерии приёмки

Полный цикл FileSelect воспроизводится; содержимое рабочих таблиц
совпадает с оригиналом на golden-партиях.

## Источник в оригинале

- Форма: `FileSelect.cpp/.dfm` (грид psi, комбобокс IP, кнопка Set,
  TMyScript создания/наполнения per-user таблиц), Main (edtMachine)
- БД: `psi`, `machines`, файловые таблицы saunders/transat/kh7700

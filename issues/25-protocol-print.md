---
title: "Шаг 25. Печать протоколов"
labels: [фаза-6, backend, frontend, тесты]
milestone: "Фаза 6 — Протоколы и печать"
---

## Цель

Центральный сценарий печати протоколов ПСИ (форма protokol, 3 759 строк):
выбор типа и замера, сборка данных, генерация PDF, браузерная печать.

## Задачи

- [ ] `GET /api/protocols/types` — типы протоколов из
      `print_protokol_types` (Name, PMI, Print_Field); выбор ID замера и
      МСК
- [ ] `POST /api/protocols/render` — сборка буфера печати (аналог
      `lianoz_new_<ID>`): данные psidata + статистика psi_stat (шаг 22) +
      нормы; генерация PDF выбранным шаблоном (шаг 24)
- [ ] Возврат PDF браузеру: предпросмотр во фрейме + печать (`window.print`)
      + скачивание — вместо ShowPreparedReport
- [ ] InsertArchive: сохранение протокола в `psi_protokol_archive` (все
      поля: N, F, C0, Cq, Q, RR, R, FT, Ft1/2, Rmax, IT, Tmax, Mono,
      Spur, C1_2C0, Slope, Shum, Shum_1, G, Fptp, L, Rc_Rb,
      Measure_Protokol_ID, Spc, …)
- [ ] InsertLianoz, CreateNorm, CreateStatTable/WriteStat — перенос
      вспомогательных процедур оригинала
- [ ] «Подготовка графиков»: графики ТЧХ → BLOB `psi_data_TCH_graphics`
      (Graph_Picture, Graph_Data, DNCH_Picture, DNCH_Data)
- [ ] «Формировать по заказам»: группировка протоколов по заказам (как
      оригинал)
- [ ] «Номера» (выбор резонаторов в протокол), «Найти» (поиск замера по
      МСК/ID)
- [ ] Экспорт RTF-ветки: Export_Type=RTF → PDF (единый канал, поведение
      согласовано с оригиналом)
- [ ] Права: оператор+

## Тесты (обязательные)

- [ ] API: render по golden-замеру — PDF содержит значения всех полей
      протокола (PyMuPDF-сравнение с C++-PDF: множества значений полей)
- [ ] Интеграционный: InsertArchive создаёт запись со всеми полями;
      повторная печать по ID из архива (шаг 27) даёт тот же PDF
- [ ] Интеграционный: `psi_data_TCH_graphics` получает PNG-графики
      (проверка BLOB)
- [ ] API: несуществующий тип/замер → 404; просмотрщик → 403
- [ ] Golden «по заказам»: группировка соответствует C++ на golden-партии
- [ ] Playwright: выбор типа → предпросмотр PDF → печать (диалог
      перехвачен), скачивание файла

## Критерии приёмки

Полный цикл «выбор типа → данные → PDF → печать → архив» работает как
protokol оригинала.

## Источник в оригинале

- Форма: `protokol.cpp/.dfm` (3 759 строк: типы, lianoz_new, InsertArchive,
  InsertLianoz, CreateNorm, CreateStatTable/WriteStat, подготовка графиков,
  «Формировать по заказам»)

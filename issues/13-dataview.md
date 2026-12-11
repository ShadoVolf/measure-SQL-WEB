---
title: "Шаг 13. Просмотр данных файла измерения (dataview)"
labels: [фаза-3, backend, frontend, тесты]
milestone: "Фаза 3 — Партии, файлы, номера, МСК"
---

## Цель

Просмотр пяти таблиц данных выбранного файла (форма «Данные» / dataview) в
вебе.

## Задачи

- [ ] `GET /api/lots/session/tables` — перечень доступных наборов по
      MachineType (Saunders: Configuration/CrystalData/SetupData/
      PostProcessData/Data; Transat/KH7700 — свои структуры полей)
- [ ] `GET /api/lots/session/data?table=<name>&page=&sort=&filter=` —
      постраничная выдача строк рабочих таблиц сессии (5 гридов
      оригинала), сортировка по колонке, фильтр-подстрока
- [ ] Фронтенд: переключатель таблиц (5 кнопок как в dataview) + грид
      `.tbl` с горизонтальным скроллом (`overflow-x`), sticky-заголовки,
      счётчик строк
- [ ] Форматирование колонок по типам файлов Saunders (fReferenceFrequency,
      fA0–fA4, fTP1–3, fIT1–2, fCrystalCut, fRelativeAngle, fWCD, fRMin/
      fRMax/fRDelta, fFMin/fFMax/fFDelta, nGroupNumber, strGroupDescription,
      fSetTemperature/fActualTemperature, fFrequencyPPM, fCurveFitPPM,
      fErrorPPM, fC0/fC1/fL/fRr, strQCStatus*, dtMeasurementTime…),
      Transat (SETUPNUM, RINGID, RINGPOS, TEMP, SETPOINT, F0_MHZ, Q_K,
      R_OHMS, C0_PF, C1_FF, W_UW, L1_MH, F0L_MHZ, FL_MHZ) и KH7700
- [ ] Доступ: оператор+ (после Set)

## Тесты (обязательные)

- [ ] API: все 5 таблиц Saunders возвращают строки после Set golden-партии;
      пустые таблицы до Set → 409 с detail
- [ ] API: пагинация/сортировка/фильтр (числа сравниваются численно,
      строки — без учёта регистра)
- [ ] API: Transat/KH7700 наборы отдаются своими колонками
- [ ] Playwright: переключение таблиц, горизонтальный скролл грида,
      sticky-заголовок

## Критерии приёмки

Оператор видит те же данные файла, что в dataview оригинала, с той же
структурой колонок.

## Источник в оригинале

- Форма: `dataview.cpp/.dfm` (кнопки Configuration/CrystalData/SetupData/
  PostProssecData/Data + 5 RzDBGrid)

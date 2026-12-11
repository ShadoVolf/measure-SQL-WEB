---
title: "Шаг 18. Обработка Transat"
labels: [фаза-4, расчёты, backend, тесты]
milestone: "Фаза 4 — Ядро расчётов"
---

## Цель

Перенести ветку Transat обработки btnWorkClick: расчёт параметров из
структур SETPOINT/TEMP/F0_MHZ/Q_K/R_OHMS/C0_PF/C1_FF/W_UW/L1_MH/F0L_MHZ/
FL_MHZ с фиксами ветки KH7700.

## Задачи

- [ ] `app/services/measure/transat.py`: чтение `transat_temp` +
      `transatconfig` рабочей сессии; привязка SetupN/BeginRing/
      FirstPosition/EndRing/LastPosition/Freq/Number/Temperature/TempN/
      FirstTemp
- [ ] Расчёт полного набора параметров (как Saunders: F, R, Q, C0, Cq, L,
      FL, Ft по ТЧХ, Чебышёв, Tmax/Tmin, IT, Fmax/Fmin/Fptp, Rmax/Rmin,
      монотонность, наклон, …) и статусов Годен/Брак/Аномал./Незамер.
- [ ] Учёт фикса **«Fix Ft problem (Transat KH7700)»** — расчёт Ft по
      данным Transat из ветки KH7700 (воспроизвести результирующую логику
      коммита)
- [ ] Тот же API-контракт, что Saunders (`POST /api/lots/session/process`),
      ветвление по MachineType
- [ ] WS-прогресс, LED, логирование — как в шаге 17

## Тесты (обязательные)

- [ ] **Golden**: полная обработка 3 эталонных Transat-партий — каждая
      колонка и статус совпадают с C++-дампами (≤ 1e-6 / точно)
- [ ] **Golden Ft**: партия, на которой проявлялся «Ft problem», — Ft
      соответствует исправленной версии оригинала
- [ ] Партия с незамеренными позициями (TempN-структуры с пропусками) —
      статусы Незамер. проставлены корректно
- [ ] API: ветвление MachineType (установка Saunders-партии не идёт в
      transat-ветку)
- [ ] Покрытие transat.py ≥ 95 %

## Критерии приёмки

Обработка Transat идентична оригиналу на golden-партиях, включая
поведение после фикса Ft.

## Источник в оригинале

- `Main.cpp` btnWorkClick (ветка Transat), коммит «Fix Ft problem
  (Transat KH7700)»
- БД: `transat_temp_<ID>`, `transatconfig_<ID>`; файловые таблицы transat

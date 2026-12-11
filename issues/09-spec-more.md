---
title: "Шаг 9. Дополнительные данные спецификации (SpcMore, SpcMore_1)"
labels: [фаза-2, backend, frontend, тесты]
milestone: "Фаза 2 — Спецификации и профили"
---

## Цель

Перенести две формы дополнительных данных спецификации: 62 поля SpcMore
(старение, полином, RR2–5, металлизация, типы ТЧХ и пр.) и электрические
параметры SpcMore_1.

## Задачи

- [ ] Расширить `GET/PUT/POST /api/specifications` всеми полями SpcMore:
      старение Old1–Old3 (min/max), Ft1–Ft4 (+t/min/max), коэффициенты
      полинома, C0_C1, RR2–RR5, Jump (скачки), MonoT, Rsphere, TGK,
      Metal (Au/Ag/Ni), MinNar, Hran, PrintProfile, TCHType, TCH_Approx_Type,
      TCH_Interval_Type, Favg, Qavg, Garmonica, AltAppprox, Mono_Approx_Type
- [ ] Электрические параметры SpcMore_1: Imax, Iust, Uust_1–3, F1, Rmax1,
      Fmax1/Fmin1, C01, Cq1, IT1, M1/M2 (min/max)
- [ ] Вкладки редактора «Доп. данные» и «Электрические» с сохранением
      перехода «Дальше» (как цепочка Spcdetail → SpcMore → SpcMore_1)
- [ ] Кнопка «Фазовые шумы» из SpcMore → вкладка норм ФШ (шаг 10)
- [ ] Валидация: числовые диапазоны, min≤max, целочисленные индексы типов

## Тесты (обязательные)

- [ ] Параметризованный тест: полный перечень полей SpcMore (62) и
      SpcMore_1 из DFM присутствует в API (список — в фикстуре, источник
      TRACEABILITY)
- [ ] Roundtrip PUT→GET всех полей, включая кириллицу и специальные
      значения (полином, PrintProfile)
- [ ] Валидация: min>max → 422; отрицательные «недопустимые» поля — 422
- [ ] Права: правка — только админ (403 для остальных)
- [ ] Playwright: переходы «Дальше» между секциями редактора работают,
      данные сохраняются при смене секции

## Критерии приёмки

Все поля двух форм перенесены (сверка тестом), цепочка редактирования как
в оригинале.

## Источник в оригинале

- Формы: `SpcMore.cpp/.dfm` (62 RzDBEdit), `SpcMore_1.cpp/.dfm`;
  кнопка Spc_PhazeNoise из SpcMore
- БД: `specification` (поля Old1–3, Ft1–4, Polinom, RR2–5, Metal_*,
  TCH*, PrintProfile, M1/M2, Uust_*)

---
title: "Шаг 27. Построение, архив и подбор протоколов"
labels: [фаза-6, backend, frontend, тесты]
milestone: "Фаза 6 — Протоколы и печать"
---

## Цель

Перенести остальные формы протоколов: построение протокола
(protokolbuild), печать архивных (Protokol_Print), подбор шаблонов
(Protokol_Select), протоколы проверки ФШ (Protokol_Proverke_PH),
добавление МСК (AddMskReal) и загрузку шаблонов (FileLoad).

## Задачи

- [ ] **protokolbuild**: мастер построения протокола — тип резонатора →
      спецификация, чек-листы параметров и номеров, «Создать», «Добавить»
      (4 списка), «Удалить», «Очистить список», прогресс-бар
- [ ] **Protokol_Print**: печать архивных протоколов — чек-лист ID из
      `psi_protokol_archive` → перегрузка в буфер (аналог lianoz_new) →
      PDF; «Добавить/Очистить/Расчет/Сформировать/Печать»
- [ ] **Protokol_Select** (админ): привязка 15 шаблонов печати к полям
      профиля `print_data`; сохранение конфигурации
- [ ] **Protokol_Proverke_PH**: протоколы проверки фазовых шумов —
      данные `phase_noise_proverka`, «Добавить/Расчет/Сформировать/
      Печать/Очистить», PDF со штрих-кодами
- [ ] **AddMskReal**: добавление протокола — `MSK_Join` (Msk_ID,
      MSK_NOM_ID, Msk_Name, Marker_ID, Psi_Protokol_ID, Marker_Numbers,
      PSI_Numbers) + журнал `psi_journal` (MSK, Spc, alln, Good, Bad,
      Dater, Operator, yearrr, mounth, Per, Machine, Measure_ID, Type,
      Anomal, Nezamer)
- [ ] **FileLoad** (админ): загрузка PDF-шаблонов в BLOB `print_files`
      (замена загрузки fr3), версии шаблонов
- [ ] Фронтенд: панели на вкладке «Протоколы» + панель «Админ» для
      Protokol_Select/FileLoad

## Тесты (обязательные)

- [ ] API: protokolbuild — golden-сценарий создаёт протокол с теми же
      данными, что C++ (параметризованный чек-лист)
- [ ] API: печать архивного протокола по ID — PDF идентичен повторной
      печати оригинала (значения полей)
- [ ] Интеграционный: Protokol_Select меняет привязку шаблонов и влияет
      на выбор шаблона при печати (шаг 25)
- [ ] API: Protokol_Proverke_PH — полный цикл «Добавить → Расчет →
      Сформировать → Печать» на golden-данных ФШ
- [ ] Интеграционный: AddMskReal — записи MSK_Join и psi_journal созданы
      со всеми полями (сверка колонок с C++)
- [ ] API: FileLoad — шаблон загружен в print_files, доступен для печати;
      права: админ-only (403 оператору)
- [ ] Playwright: мастер protokolbuild проходит все шаги; чек-листы
      работают

## Критерии приёмки

Все шесть под-функций протокольного контура переносятся и работают на
golden-данных; админ-функции закрыты правами.

## Источник в оригинале

- Формы: `protokolbuild.cpp`, `Protokol_Print.cpp`, `Protokol_Select.cpp`,
  `Protokol_Proverke_PH.cpp`, `AddMskReal.cpp`, `FileLoad.cpp`
- БД: `psi_protokol_archive`, `print_data`, `print_files`,
  `phase_noise_proverka`, `msk_join`, `psi_journal`

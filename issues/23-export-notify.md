---
title: "Шаг 23. Экспорт Excel, журнал и уведомления FTP/e-mail"
labels: [фаза-5, backend, тесты]
milestone: "Фаза 5 — Результаты и статистика"
---

## Цель

Экспорт результатов и архива в Excel (замена OLE на openpyxl), журнал
ReportExport, публикация протоколов по FTP и e-mail-уведомления.

## Задачи

- [ ] `app/services/export_xls.py`: экспорт результатов (грид шага 21) и
      таблицы архива (шаг 33) в .xlsx — структура листов (заголовки,
      порядок колонок, форматы чисел) как у OLE-экспорта оригинала
- [ ] `POST /api/lots/{id}/export` — выгрузка файла браузером
      (Content-Disposition); локальный кэш в ReportDir/LocDyr из опций
- [ ] `app/services/notify.py`:
      - FTP (ftplib): публикация PDF-отчётов на 172.16.20.18
        (FTPROOT/ReportsPDF, /Export), ссылки вида
        `http://172.16.20.18/FTPROOT/…`; флаг Send_data_to_ftp
      - SMTP (smtplib): HTML-письма «Измерена МСК …» (ПСИ и ФШ) спискам
        из `Oversight`/`Email`, всегда копия ExportAll@npk2.morion
- [ ] Журнал `ReportExport`: запись (MSK, Measure_ID, SPC, Factory, Lot,
      PsiFile, ExportPsiFile, PHFile, ExportPHFile) при каждой публикации
- [ ] Очередь отправки: неудачные FTP/SMTP — повтор с backoff, статус
      виден в логах (панель «Логи»)
- [ ] Тело письма/ссылки — шаблоны оригинала (HTML)
- [ ] Настройки из опций: ReportDir, Export_Type (PDF/RTF), LocDyr,
      Send_data_to_ftp

## Тесты (обязательные)

- [ ] Unit (openpyxl): структура xlsx — листы/заголовки/колонки/форматы
      соответствуют фикс-эталону (golden-файл, снятый с OLE-экспорта
      оригинала); кириллица без порчи
- [ ] Интеграционный: FTP-мок (локальный ftpd) — файлы опубликованы,
      ReportExport записи созданы; сбой FTP — повтор и лог
- [ ] Интеграционный: SMTP-мок (aiosmtpd) — письмо получателям из
      Oversight/Email + копия; HTML-содержимое содержит МСК и ссылку
- [ ] API: 403 просмотрщику; флаг Send_data_to_ftp=false — публикация
      не выполняется
- [ ] API: экспорт при пустой выборке → 422 с detail

## Критерии приёмки

Экспорт Excel идентичен по структуре оригиналу; публикация и письма
работают (на моках), журнал ведётся.

## Источник в оригинале

- `Result.cpp` (Excel OLE-экспорт, «Добавить в журнал»), `protokol.cpp`
  (FTP/SMTP-отправка), Data.cpp (ReportExport, Oversight, Email),
  `options.cpp` (Send_data_to_ftp, ReportDir, Export_Type, LocDyr)

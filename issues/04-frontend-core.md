---
title: "Шаг 4. Фронтенд-каркас: тёмная тема и вкладки (по образцу RoketBot)"
labels: [фаза-1, frontend, тесты]
milestone: "Фаза 1 — Каркас веб-приложения"
---

## Цель

Одностраничный фронтенд без сборки (`static/index.html` + `app.js` +
`style.css` + `charts.js`), визуально и структурно повторяющий дизайн-систему
RoketBot, с 11 вкладками приложения measure-SQL-WEB.

## Задачи

- [ ] `style.css`: все 12 CSS-переменных RoketBot (`--bg:#0f172a`,
      `--bg-panel:#111c33`, `--bg-card:#16233f`, `--bg-input:#0b1220`,
      `--border:#24365c`, `--text:#dbe6f5`, `--muted:#7f93b5`,
      `--accent:#4f8ef7`, `--accent-2:#22c55e`, `--danger:#ef4444`,
      `--warn:#f59e0b`, `--radius:10px`); компоненты `.cards/.card/.card-title/
      .big/.kv`, `.btn(.primary/.danger)/.actions-row`, `.pill(.running/
      .starting/.error)`, `.tab(.active)`, `.tbl`, `.log-line/.lvl-*`,
      `.badge`, `.toast(.error)`, `.modal-backdrop/.modal`, `.panel-lock`,
      `.notice`, `.timeline/.bar/.tip`, `[hidden]`-фикс
- [ ] `index.html`: каркас `header.topbar` (бренд «MSW», статус-пилюля,
      пользователь) → `nav.tabs` → 11 панелей (§3.4 PLAN.md: Обзор, Партии,
      Спецификации, Результаты, Протоколы, Спецфункции, Архив, Графики,
      Логи, Настройки, Админ) → `footer.statusbar` → модалка входа → `#toast`
- [ ] LED-конвейер главной панели: 5 индикаторов
      «Спецификация → Файл → Номера → Финиш → Печать» (аналог `ledSpc`,
      `ledFile`, `ledNumbers`, `ledFinish`, `ledPrint`): CSS-«светодиоды»,
      состояния off/active/done; строка статуса (аналог VrMatrix) и часы
- [ ] `app.js`: `state`, хелперы `$/$$`, fetch-обёртка `api()` с
      401-перехватом → модалка входа; `post/put/del`-хелперы; переключение
      вкладок с ленивой загрузкой; `PROTECTED_TABS` с panel-lock
- [ ] Компоненты-заглушки для всех панелей (карточки «данные шага №N»),
      которые последующие шаги наполняют
- [ ] `charts.js`: canvas-sparkline и CSS-таймлайн из RoketBot (переиспользовать
      код `drawSpark`), заготовка линейного графика (для ТЧХ/L(f))
- [ ] Тосты, модалки (Esc/backdrop), дебаунс поиска — по RoketBot
- [ ] Экранирование `esc()` во всех рендерах innerHTML
- [ ] Адаптив: `@media (max-width: 900px)` — одноколоночность; гриды
      `repeat(auto-fit, minmax(240px, 1fr))`
- [ ] Никаких CDN/внешних зависимостей — только локальные файлы (проверка
      grep в CI)

## Тесты (обязательные)

- [ ] Playwright smoke: каждая из 11 вкладок открывается и переключается;
      активная панель меняется
- [ ] Playwright: клик по защищённой вкладке без сессии → модалка входа
- [ ] Playwright: LED-конвейер рендерится (5 индикаторов), переключение
      состояний классами
- [ ] Unit (node --test или pytest через playwright evaluate): `api()`
      при 401 открывает модалку; `esc()` экранирует `<script>`
- [ ] CI-проверка: в `static/` нет внешних URL (http/https-ссылок кроме
      комментариев)

## Критерии приёмки

Страница выглядит как консоль RoketBot (тот же визуальный язык), все 11
вкладок-каркасов на месте, вход работает через модалку (после шага 5 —
полностью), горизонтальный скролл отсутствует при 375px.

## Источник в оригинале

- RoketBot: `static/index.html`, `static/style.css`, `static/app.js`
- MeasureSQL: Main.dfm (LED-конвейер, VrMatrix, VrClock), options (цвета)

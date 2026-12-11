# measure-SQL-WEB

Веб-версия АРМ **«Измерение резонаторов НПК-2»** — перенос desktop-приложения
[MeasureSQL](https://github.com/ShadoVolf/MeasureSQL/tree/KH7700/MeasureSQL)
(ветка `KH7700`, C++ Builder 6) на веб-интерфейс **с полным сохранением всех
функций и бизнес-логики**. Внешний вид и логика интерфейса берутся с проекта
[RoketBot](https://github.com/ShadoVolf/RoketBot) (FastAPI + статический
фронтенд без сборки, тёмная тема, вкладки, cookie-сессии, живые логи).

## Что делает система

Приёмо-сдаточные испытания (ПСИ) кварцевых резонаторов на автоматизированных
установках **Saunders**, **Transat** и **KH7700**: приём файловых данных
установок из БД, расчёт параметров резонаторов (F, R, Q, C0, Cq, L, FL, Rb,
Spur, Ft, ТЧХ-аппроксимация полиномами Чебышёва, Tmax/Tmin, IT, Fmax/Fmin,
Rmax/Rmin, монотонность, наклон и др.), разбраковка по допускам спецификации,
протоколы (PDF, штрих-коды), статистика (CPK), перемер, совмещение замеров,
старение (до 5 замеров), фазовые шумы, подбор пар, архив измерений, графики,
термодатчики и эталон.

## Документация

| Документ | Назначение |
| --- | --- |
| [PLAN.md](PLAN.md) | Пошаговый план переработки с чекбоксами (39 шагов = 39 issues) |
| [docs/TRACEABILITY.md](docs/TRACEABILITY.md) | Трассировочная матрица: все формы C++ → модули веб-приложения |
| [docs/TESTING.md](docs/TESTING.md) | Стратегия тестирования, golden-тесты, пороги покрытия |
| [issues/](issues/) | Файлы issues (по одному на шаг, с чекбоксами задач и тестов) |
| [scripts/create_issues.py](scripts/create_issues.py) | Создание issues и milestones в этом репозитории через GitHub API |

## Целевой стек

- **Backend**: Python 3.12, FastAPI + uvicorn, SQLAlchemy 2.0 (MySQL, база
  `coordinator`), отчёты — reportlab + PyMuPDF, Excel — openpyxl,
  графики — matplotlib (сервер) + canvas (браузер).
- **Frontend**: `static/index.html` + `app.js` + `style.css` — без Node-сборки,
  дизайн-система и паттерны RoketBot (тёмная тема, вкладки, `.cards`, `.tbl`,
  тосты, модалки, panel-lock, fetch-обёртка с 401-перехватом).
- **Тесты**: pytest + httpx (API), golden-тесты расчётов против эталонных
  данных C++, Playwright (E2E), coverage ≥ 85 % в CI (GitHub Actions).
- **Развёртывание**: Docker + docker-compose (web + MySQL), systemd.

## Статус

Проект в стадии планирования. Выполнение ведётся по [PLAN.md](PLAN.md);
каждый шаг плана заведён отдельным issue (см. [issues/](issues/)) и отмечается
чекбоксом и там, и там.

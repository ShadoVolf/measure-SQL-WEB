#!/usr/bin/env python3
"""
Создание issues, labels и milestones в репозитории measure-SQL-WEB по файлам
issues/*.md (план переработки MeasureSQL → web, см. PLAN.md).

Использование:
    export GITHUB_TOKEN=ghp_...        # токен с правом repo (classic) или
                                       # fine-grained: Issues: Read/Write
    python scripts/create_issues.py                 # создать всё
    python scripts/create_issues.py --dry-run        # показать, что будет сделано
    python scripts/create_issues.py --only 5 6       # только шаги 5 и 6
    python scripts/create_issues.py --repo OWNER/REPO

Только стандартная библиотека (urllib), ничего ставить не нужно.
Повторный запуск безопасен: созданные ранее issues (по совпадению заголовка)
пропускаются, labels/milestones создаются при отсутствии.

Токен передаётся переменной окружения GITHUB_TOKEN или флагом --token.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_REPO = "ShadoVolf/measure-SQL-WEB"
API = "https://api.github.com"

LABEL_COLORS = {
    "фаза-0": "1d76db", "фаза-1": "0e8a16", "фаза-2": "5319e7",
    "фаза-3": "fbca04", "фаза-4": "d93f0b", "фаза-5": "c5def5",
    "фаза-6": "b60205", "фаза-7": "0e8a16", "фаза-8": "1d76db",
    "фаза-9": "5319e7",
    "инфраструктура": "333333", "бд": "006b75", "backend": "0052cc",
    "frontend": "c2e0c6", "расчёты": "d4c5f9", "тесты": "0e8a16",
    "документация": "0075ca", "развертывание": "e99695",
}
MILESTONE_ORDER = [
    "Фаза 0 — Инфраструктура и данные",
    "Фаза 1 — Каркас веб-приложения",
    "Фаза 2 — Спецификации и профили",
    "Фаза 3 — Партии, файлы, номера, МСК",
    "Фаза 4 — Ядро расчётов",
    "Фаза 5 — Результаты и статистика",
    "Фаза 6 — Протоколы и печать",
    "Фаза 7 — Специальные функции",
    "Фаза 8 — Архив и графики",
    "Фаза 9 — Опции, аудит, E2E, развёртывание",
]
FRONT_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
KV_RE = re.compile(r"^(\w+):\s*(.+)$", re.M)
LIST_RE = re.compile(r"^(\w+):\s*\[(.*?)\]\s*$", re.M)


def die(msg: str) -> None:
    print(f"ОШИБКА: {msg}", file=sys.stderr)
    sys.exit(1)


def parse_issue(path: Path) -> dict:
    """Разбор файла issue: frontmatter (title/labels/milestone) + тело."""
    text = path.read_text(encoding="utf-8")
    m = FRONT_RE.match(text)
    if not m:
        die(f"{path.name}: нет frontmatter (--- title: ... ---)")
    meta: dict = {"title": "", "labels": [], "milestone": ""}
    for kv in KV_RE.findall(m.group(1)):
        key, val = kv[0].strip(), kv[1].strip().strip('"')
        if key == "labels":
            continue
        meta[key] = val
    for key, val in LIST_RE.findall(m.group(1)):
        if key == "labels":
            meta["labels"] = [x.strip() for x in val.split(",") if x.strip()]
    meta["body"] = text[m.end():].strip()
    if not meta["title"]:
        die(f"{path.name}: пустой title")
    return meta


class GH:
    def __init__(self, token: str, repo: str, dry_run: bool = False):
        self.token = token
        self.repo = repo
        self.dry = dry_run

    def request(self, method: str, url: str, payload: dict | None = None,
                expect: tuple[int, ...] = (200, 201)) -> dict:
        if self.dry:
            print(f"  [dry-run] {method} {url}"
                  + (f" :: {json.dumps(payload, ensure_ascii=False)[:120]}"
                     if payload else ""))
            return {}
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8") \
            if payload is not None else None
        req = urllib.request.Request(
            url, data=data, method=method,
            headers={
                "Authorization": f"Bearer {self.token}",
                "Accept": "application/vnd.github+json",
                "Content-Type": "application/json; charset=utf-8",
                "X-GitHub-Api-Version": "2022-11-28",
            })
        for attempt in range(5):
            try:
                with urllib.request.urlopen(req, timeout=60) as resp:
                    body = resp.read().decode("utf-8")
                    return json.loads(body) if body else {}
            except urllib.error.HTTPError as e:
                body = e.read().decode("utf-8", "replace")
                if e.code in (403, 429) and "rate limit" in body.lower():
                    wait = 5 * (attempt + 1)
                    print(f"  rate limit, пауза {wait} c…")
                    time.sleep(wait)
                    continue
                if e.code == 422 and method == "POST":
                    # уже существует (label/milestone) — не ошибка
                    return {"_conflict": True, "_body": body}
                if e.code in expect:
                    return {"_http_error": e.code}
                die(f"GitHub API {e.code} на {method} {url}: {body[:300]}")
            except urllib.error.URLError as e:
                wait = 3 * (attempt + 1)
                print(f"  сеть ({e}), повтор через {wait} с…")
                time.sleep(wait)
        die(f"не удалось выполнить {method} {url} после 5 попыток")
        return {}

    # --- labels / milestones -------------------------------------------------

    def existing_labels(self) -> set[str]:
        out, page = set(), 1
        while True:
            batch = self.request("GET", f"{API}/repos/{self.repo}/labels"
                                    f"?per_page=100&page={page}")
            names = [l.get("name") for l in batch if isinstance(l, dict)]
            if not names:
                return out
            out.update(names)
            if len(names) < 100:
                return out
            page += 1

    def ensure_labels(self) -> None:
        have = self.existing_labels()
        for name, color in LABEL_COLORS.items():
            if name in have:
                continue
            print(f"label: {name}")
            self.request("POST", f"{API}/repos/{self.repo}/labels",
                         {"name": name, "color": color})

    def ensure_milestones(self) -> dict[str, int]:
        result: dict[str, int] = {}
        page = 1
        existing: dict[str, int] = {}
        while True:
            batch = self.request(
                "GET", f"{API}/repos/{self.repo}/milestones"
                       f"?state=open&per_page=100&page={page}")
            if not batch:
                break
            for ms in batch:
                if isinstance(ms, dict) and ms.get("number"):
                    existing[ms["title"]] = ms["number"]
            if len(batch) < 100:
                break
            page += 1
        for title in MILESTONE_ORDER:
            if title in existing:
                result[title] = existing[title]
                continue
            print(f"milestone: {title}")
            created = self.request(
                "POST", f"{API}/repos/{self.repo}/milestones",
                {"title": title, "description":
                 "Шаги плана PLAN.md (перенос MeasureSQL на web)"})
            if created.get("number"):
                result[title] = created["number"]
        return result

    # --- issues ---------------------------------------------------------------

    def existing_issue_titles(self) -> dict[str, int]:
        titles: dict[str, int] = {}
        page = 1
        while True:
            batch = self.request(
                "GET", f"{API}/repos/{self.repo}/issues"
                       f"?state=all&per_page=100&page={page}")
            if not batch:
                return titles
            for it in batch:
                if isinstance(it, dict) and "pull_request" not in it:
                    titles[it["title"]] = it["number"]
            if len(batch) < 100:
                return titles
            page += 1


def step_of(title: str) -> int | None:
    """Номер шага из заголовка «Шаг N. …» (или None)."""
    m = re.match(r"^Шаг (\d+)\.", title)
    return int(m.group(1)) if m else None


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Создание issues плана measure-SQL-WEB")
    ap.add_argument("--repo", default=DEFAULT_REPO,
                    help=f"репозиторий OWNER/REPO (по умолчанию {DEFAULT_REPO})")
    ap.add_argument("--token", default=os.environ.get("GITHUB_TOKEN", ""),
                    help="токен GitHub (или переменная GITHUB_TOKEN)")
    ap.add_argument("--only", nargs="*", type=int, default=None,
                    metavar="N", help="создать только шаги с этими номерами")
    ap.add_argument("--dry-run", action="store_true",
                    help="ничего не создавать, показать действия")
    args = ap.parse_args()

    if not args.dry_run and not args.token:
        die("нет токена: передайте --token или переменную окружения "
            "GITHUB_TOKEN (нужны права на issues репозитория)")

    here = Path(__file__).resolve().parent
    issues_dir = here.parent / "issues"
    files = sorted(p for p in issues_dir.glob("*.md")
                   if re.match(r"^\d\d-", p.name) and p.name != "00-index.md")
    if not files:
        die(f"в {issues_dir} нет файлов NN-*.md")

    gh = GH(args.token, args.repo, dry_run=args.dry_run)
    parsed = [parse_issue(p) for p in files]
    if args.only:
        parsed = [p for p in parsed if step_of(p["title"]) in args.only]
        if not parsed:
            die("по --only ничего не найдено (проверьте номера шагов)")

    if not args.dry_run:
        gh.request("GET", f"{API}/repos/{args.repo}")  # проверка доступа

    gh.ensure_labels()
    milestones = gh.ensure_milestones()
    existing = gh.existing_issue_titles()

    report: list[tuple[str, str, int | None]] = []
    created = skipped = 0
    for meta in parsed:
        if meta["title"] in existing:
            print(f"issue уже существует, пропуск: {meta['title']} "
                  f"(#{existing[meta['title']]})")
            report.append((meta["title"], "existing",
                           existing[meta["title"]]))
            skipped += 1
            continue
        payload: dict = {
            "title": meta["title"],
            "body": meta["body"],
            "labels": meta["labels"],
        }
        ms = milestones.get(meta["milestone"])
        if ms:
            payload["milestone"] = ms
        res = gh.request("POST", f"{API}/repos/{args.repo}/issues", payload)
        num = res.get("number")
        url = res.get("html_url", "")
        status = "dry-run" if args.dry_run else "created"
        print(f"{status} issue #{num if num else '-'}: {meta['title']}  {url}")
        report.append((meta["title"], status, num))
        created += 1
        time.sleep(1.0)  # бережём rate limit

    out = here.parent / "created_issues.txt"
    with out.open("w", encoding="utf-8") as f:
        for title, status, num in report:
            f.write(f"#{num if num else '-'}\t{status}\t{title}\n")
    print(f"\nГотово: создано {created}, пропущено (уже есть) {skipped}."
          f" Отчёт: {out}")
    if not args.dry_run and created:
        print("Теперь закоммитьте и запушьте PLAN.md, README.md, docs/ и "
              "issues/ — ссылки в issues станут рабочими.")


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""QA pipeline linter — engine (Block 1).

Детермінований рушій: парсинг markdown (секції, таблиці, картки), збір звіту.
Лише stdlib. Семантики не судить — лише структура/лічба/словник/ID/ланцюг.
Контракт-джерело: format-contract.json (поруч).
"""

import re
import sys
from collections import Counter


def setup_utf8():
    """Звіт українською — форсуємо UTF-8 на stdout/stderr (Windows cp1252)."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass


_HEAD_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
_SEP_RE = re.compile(r"^\s*\|?[\s:|-]+\|?\s*$")  # рядок-роздільник таблиці | --- | --- |


def strip_md(text):
    """Прибрати markdown-оздоблення з мітки/клітинки: жир **, інлайн-код `, пробіли."""
    return text.replace("**", "").replace("`", "").strip()


def heading_lines(text):
    """Усі рядки-заголовки (повні, напр. '## Результати'), по порядку."""
    out = []
    for line in text.splitlines():
        if _HEAD_RE.match(line):
            out.append(line.rstrip())
    return out


class Section:
    """Секція: рівень (# -> 1), повний заголовок-рядок, номер рядка, тіло."""

    __slots__ = ("level", "title", "line_no", "body")

    def __init__(self, level, title, line_no):
        self.level = level
        self.title = title          # повний рядок, напр. '## Результати'
        self.line_no = line_no
        self.body = []              # рядки до наступного заголовка


def parse_sections(text):
    """Список Section у порядку появи. Тіло — рядки до наступного заголовка будь-якого рівня."""
    sections = []
    for i, line in enumerate(text.splitlines(), 1):
        m = _HEAD_RE.match(line)
        if m:
            sections.append(Section(len(m.group(1)), line.rstrip(), i))
        elif sections:
            sections[-1].body.append(line)
    return sections


def _row_cells(line):
    """Клітинки markdown-рядка таблиці (без крайніх |, обрізані)."""
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_tables(lines):
    """Таблиці у списку рядків. Кожна: {'header': [...], 'rows': [[...], ...], 'line_no': n}.
    Таблиця = рядок-шапка + рядок-роздільник + рядки даних, усі починаються з '|'."""
    tables = []
    i, n = 0, len(lines)
    while i < n:
        if lines[i].lstrip().startswith("|"):
            start = i
            block = []
            while i < n and lines[i].lstrip().startswith("|"):
                block.append(lines[i])
                i += 1
            if len(block) >= 2 and _SEP_RE.match(block[1]):
                rows = [_row_cells(r) for r in block[2:] if r.strip()]
                tables.append({"header": _row_cells(block[0]), "rows": rows, "line_no": start})
        else:
            i += 1
    return tables


def find_section(sections, heading):
    """Перша секція з точним заголовком-рядком (напр. '## Результати') або None."""
    for s in sections:
        if s.title == heading:
            return s
    return None


def tables_in(sections, heading):
    """Таблиці в тілі секції з даним заголовком (порожньо, якщо секції нема)."""
    s = find_section(sections, heading)
    return parse_tables(s.body) if s else []


def child_sections(sections, parent_heading, min_level=3):
    """Глибші секції під батьківським заголовком — до наступного рівня ≤ батьківського.
    Напр. картки (### ...) під '## Знахідки'."""
    out = []
    collecting = False
    parent_level = None
    for s in sections:
        if not collecting:
            if s.title == parent_heading:
                collecting = True
                parent_level = s.level
            continue
        if s.level <= parent_level:
            break
        if s.level >= min_level:
            out.append(s)
    return out


def card_fields(section):
    """Поля-мітки картки: рядки тіла виду '- **Мітка:** ...' -> {'Мітка', ...}."""
    labels = set()
    for line in section.body:
        m = re.match(r"^\s*[-*]\s+\*\*(.+?):\*\*", line)
        if m:
            labels.add(m.group(1).strip())
    return labels


class Report:
    """Збір результатів. severity: FAIL / WARN / INFO."""

    def __init__(self):
        self.items = []  # (severity, artifact, check_id, message)

    def add(self, severity, artifact, check_id, message):
        self.items.append((severity, artifact, check_id, message))

    def fail(self, artifact, check_id, message):
        self.add("FAIL", artifact, check_id, message)

    def warn(self, artifact, check_id, message):
        self.add("WARN", artifact, check_id, message)

    def info(self, artifact, check_id, message):
        self.add("INFO", artifact, check_id, message)

    def counts(self):
        return Counter(sev for sev, _, _, _ in self.items)

    def exit_code(self):
        return 1 if any(sev == "FAIL" for sev, _, _, _ in self.items) else 0

    def render(self, show_info=True):
        order = {"FAIL": 0, "WARN": 1, "INFO": 2}
        lines = []
        for sev, art, cid, msg in sorted(self.items, key=lambda x: (order.get(x[0], 9), x[1])):
            if sev == "INFO" and not show_info:
                continue
            lines.append(f"[{sev}] {art} :: {cid} — {msg}")
        c = self.counts()
        lines.append(f"\n=== {c.get('FAIL', 0)} FAIL · {c.get('WARN', 0)} WARN · {c.get('INFO', 0)} INFO ===")
        return "\n".join(lines)

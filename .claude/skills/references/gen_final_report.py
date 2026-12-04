# -*- coding: utf-8 -*-
"""QA pipeline — генератор final-report (Блок 6, DERIVE).

Обчислює похідний final-report із upstream-артефактів папки прогону. Це
«авторитетний крос-чек»: скіл final-report кличе його й вирівнює свій вивід.
Семантику не вигадує — лише агрегує наявне. Лише stdlib.

Запуск:  python gen_final_report.py <папка-прогону> [--out <файл>]
"""

import argparse
import os
import re
import sys

import lint
import lint_engine as E


def _num(s):
    s = E.strip_md(s)
    return int(s) if re.fullmatch(r"\d+", s) else None


def _summary(sections, total_col):
    """[(статус, N)] із «### Підсумок проходження» (беремо колонку total_col)."""
    tabs = E.tables_in(sections, "### Підсумок проходження")
    out = []
    if tabs:
        h = tabs[0]["header"]
        ti = h.index(total_col) if total_col in h else len(h) - 1
        for r in tabs[0]["rows"]:
            lbl = E.strip_md(r[0])
            v = _num(r[ti]) if ti < len(r) else None
            if lbl and v is not None and lbl not in ("Усього", "Усього рядків"):
                out.append((lbl, v))
    return out


def _results_list(sections, status_mode="plain"):
    """[(ID, назва, статус)] із «## Результати». status_mode: plain|embedded."""
    tabs = E.tables_in(sections, "## Результати:")
    rows = []
    if not tabs:
        return rows
    h = tabs[0]["header"]
    idi = h.index("ID") if "ID" in h else 0
    nmi = h.index("Назва / пункт") if "Назва / пункт" in h else 1
    sti = h.index("Статус") if "Статус" in h else None
    emi = next((i for i, c in enumerate(h) if c.startswith("Результат аспектів")), None)
    for r in tabs[0]["rows"]:
        idv = E.strip_md(r[idi]) if idi < len(r) else ""
        nm = E.strip_md(r[nmi]) if nmi < len(r) else ""
        if status_mode == "plain" and sti is not None and sti < len(r):
            st = E.strip_md(r[sti])
        elif emi is not None and emi < len(r):
            cell = E.strip_md(r[emi])
            st = cell.split("→", 1)[1].strip() if "→" in cell else cell
        else:
            st = ""
        if idv:
            rows.append((idv, nm, st))
    return rows


def _bullets(text):
    out = {}
    for line in text.splitlines():
        m = re.match(r"^\s*[-*]\s+(.+)$", line)
        if m:
            s = m.group(1).replace("*", "").replace("`", "").strip()
            mm = re.match(r"^(.+?):\s*(\d+)\b", s)
            if mm:
                out[mm.group(1).strip()] = int(mm.group(2))
    return out


def _coverage_summary(sections):
    """{стан: N} із checklist «## Підсумок покриття»."""
    tabs = E.tables_in(sections, "## Підсумок покриття:")
    out = {}
    if tabs:
        for r in tabs[0]["rows"]:
            v = _num(r[1]) if len(r) > 1 else None
            if v is not None:
                out[E.strip_md(r[0])] = v
    return out


def _table(headers, rows):
    """Markdown-таблиця."""
    line = lambda cs: "| " + " | ".join(cs) + " |"
    out = [line(headers), line(["---"] * len(headers))]
    out += [line([str(c) for c in r]) for r in rows]
    return "\n".join(out)


def generate(folder):
    contract = lint.load_contract()
    found = lint.discover(folder, contract)
    P = {}
    for name, info in found.items():
        text = open(info["path"], encoding="utf-8").read()
        P[name] = {"text": text, "sec": E.parse_sections(text), "info": info}

    key = next((i["key"] for i in found.values()), "<ISSUEKEY>")
    L = []
    L.append(f"# Final Report — згенеровано\n")
    L.append(f"Тікет: `{key}`  ")
    for label, nm in (("Вимоги", "requirements-grooming"), ("Чекліст", "qa-checklist"),
                      ("Тест-кейси", "qa-test-cases"), ("Code Review", "code-review"),
                      ("Backend Testing", "backend-testing"), ("Web Testing", "web-testing"),
                      ("Аналіз дефектів", "defect-analysis")):
        if nm in found:
            L.append(f"{label}: `{found[nm]['file']}`  ")
    L.append("")

    # §1
    if "qa-checklist" in P:
        cov = _coverage_summary(P["qa-checklist"]["sec"])
        L.append("## Покриття вимог:\n")
        for b in ("Прямо покрито", "Покрито через", "Частково покрито", "Не покрито", "Усього вимог"):
            if b in cov:
                L.append(f"- **{b}**: {cov[b]}")
        att = E.tables_in(P["qa-checklist"]["sec"], "### Потребують уваги:")
        if att and att[0]["rows"]:
            L.append("\nПояснення непокритих / неузгоджених вимог:\n")
            L.append(_table(["REQ", "Стан", "Причина (за джерелом)"],
                            [[E.strip_md(c) for c in r[:3]] for r in att[0]["rows"]]))
        L.append("")

    # §2
    if "qa-test-cases" in P:
        b = _bullets(P["qa-test-cases"]["text"])
        L.append("## Тест-кейси та структурні пункти:\n")
        for lbl in ("Пунктів чекліста з власними тест-кейсами",
                    "Пунктів, додатково покритих іншими тест-кейсами",
                    "Структурних пунктів (без тест-кейсів)", "Усього пунктів чекліста"):
            if lbl in b:
                L.append(f"- **{lbl}**: {b[lbl]}")
        L.append("")

    # §3 / §4 / §5
    for title, nm, tcol, mode in (("Code Review", "code-review", "Усього", "plain"),
                                  ("Backend Testing", "backend-testing", "Усього", "embedded"),
                                  ("Web Testing", "web-testing", "Усього", "embedded")):
        if nm not in P:
            continue
        sec = P[nm]["sec"]
        L.append(f"## {title}:\n\n**Підсумок проходження**:\n")
        for st, n in _summary(sec, tcol):
            L.append(f"- **{st}**: {n}")
        rows = _results_list(sec, mode)
        total = sum(n for _, n in _summary(sec, tcol))
        L.append(f"- **Усього перевірок**: {total}\n")
        L.append(_table(["ID", "Назва", "Статус"], [[i, n, s] for i, n, s in rows]))
        L.append("")

    # §6 — баги (з defect-analysis: FAIL CONFIRMED/FAIL; ланцюг з «Джерела»)
    if "defect-analysis" in P:
        dtab = E.tables_in(P["defect-analysis"]["sec"], "## Результати:")
        bugs = []
        if dtab:
            h = dtab[0]["header"]
            vi = h.index("Вердикт") if "Вердикт" in h else len(h) - 1
            asi = h.index("Аспект / Поверхня") if "Аспект / Поверхня" in h else 2
            nmi = h.index("Знахідка") if "Знахідка" in h else 1
            sri = h.index("Джерела") if "Джерела" in h else 3
            for r in dtab[0]["rows"]:
                vb = E.strip_md(r[vi]) if vi < len(r) else ""
                if vb in ("FAIL CONFIRMED", "FAIL"):
                    bugs.append([E.strip_md(r[asi]) if asi < len(r) else "",
                                 E.strip_md(r[nmi]) if nmi < len(r) else "",
                                 E.strip_md(r[sri]) if sri < len(r) else ""])
        if bugs:
            L.append("## Зафіксовані баги:\n")
            L.append(f"**Усього**: {len(bugs)}\n")
            L.append(_table(["ID / аспект", "Назва", "Де зафіксовано"], bugs))
            L.append("")

    # §7 — блокери / N/A
    blockers = []
    nas = []
    # code-review Blocker-рядки
    if "code-review" in P:
        for idv, nm, st in _results_list(P["code-review"]["sec"], "plain"):
            if st == "Blocker":
                blockers.append((idv, nm, "code-review"))
    # backend/web Заблоковано / N/A-сигнали з bullet-груп
    for nm, heading in (("backend-testing", "## Передано далі:"), ("web-testing", "## Зведення знахідок:")):
        if nm not in P:
            continue
        sec = E.find_section(P[nm]["sec"], heading)
        if not sec:
            continue
        group = None
        for line in sec.body:
            s = line.strip()
            top = re.match(r"^[-*]\s+\*\*(.+?):?\*\*", s)
            if top and not line.startswith(("  ", "\t")):
                g = top.group(1)
                group = "bl" if "Заблоковано" in g else "na" if "N/A" in g else None
                continue
            im = re.match(r"^\s{1,}[-*]\s+`([^`]+)`\s*[—-]\s*(.+)$", line)
            if im and group:
                tok, reason = im.group(1), im.group(2).strip()
                if group == "bl":
                    blockers.append((tok, reason, nm))
                elif group == "na" and "REJECTED" not in line:  # §7 N/A — лише N/A CONFIRMED
                    nas.append((tok, reason, nm))
    if blockers or nas:
        L.append("## Блокери / N/A:\n")
        if blockers:
            L.append(f"**Блокери**: {len(blockers)}\n")
            L.append(_table(["ID / аспект", "Причина / назва", "Джерело"], [[a, b, c] for a, b, c in blockers]))
            L.append("")
        if nas:
            L.append(f"**N/A-сигнали**: {len(nas)}\n")
            L.append(_table(["ID / аспект", "Суть", "Джерело"], [[a, b, c] for a, b, c in nas]))
        else:
            L.append("**N/A-сигнали**: 0")
        L.append("")

    # §8 — аналіз дефектів
    if "defect-analysis" in P:
        b = _bullets("\n".join(E.find_section(P["defect-analysis"]["sec"], "## Підсумок:").body)
                     if E.find_section(P["defect-analysis"]["sec"], "## Підсумок:") else "")
        dtab = E.tables_in(P["defect-analysis"]["sec"], "## Результати:")
        L.append("## Аналіз дефектів:\n\n**Підсумок**:\n")
        for lbl in ("Унікальних дефектів", "FAIL CONFIRMED", "FAIL REJECTED", "BLOCKED"):
            if lbl in b:
                L.append(f"- **{lbl}**: {b[lbl]}")
        if dtab:
            L.append("")
            L.append(_table(["D-ID", "ID / аспект [тег]", "Знахідка", "Вердикт"],
                            [[E.strip_md(c) for c in r[:4]] for r in dtab[0]["rows"]]))
        L.append("")

    return "\n".join(L)


def main(argv=None):
    E.setup_utf8()
    ap = argparse.ArgumentParser(description="Генератор похідного final-report")
    ap.add_argument("folder")
    ap.add_argument("--out", default=None, help="записати у файл замість stdout")
    args = ap.parse_args(argv)
    if not os.path.isdir(args.folder):
        print(f"Немає такої папки: {args.folder}")
        return 2
    md = generate(args.folder)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(md)
        print(f"Записано: {args.out}")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())

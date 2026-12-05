# -*- coding: utf-8 -*-
"""QA pipeline linter — self-test (Блок 5).

Регресійний набір: будує фікстури з golden-еталонів, стверджує, що лінтер
чистий (позитив), і що навмисні дефекти ловляться (негатив). Лише stdlib.

Запуск:  python selftest.py      (код виходу 0 — усі кейси пройшли)
"""

import glob
import os
import re
import shutil
import tempfile

import lint
import lint_engine as E

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # «Шаблони скілів»
CONTRACT = lint.load_contract()
KEY = "DEMO-1234"


def build_fixtures(dst):
    shutil.rmtree(dst, ignore_errors=True)
    os.makedirs(dst)
    # Приклади розкидані по уроках: <LESSONS>/Урок N/Шаблон укр/<skill>/references/<suffix>-example.md
    LESSONS = os.path.dirname(os.path.dirname(HERE))
    SKILL_DIR = {
        "jira-task-context": r"Урок 2 (jira-task-context)\Шаблон укр\jira-task-context",
        "requirements-grooming": r"Урок 3 (req-grooming)\Шаблон укр\requirements-grooming",
        "qa-checklist": r"Урок 4 (checklist)\Шаблон укр\qa-checklist",
        "qa-test-cases": r"Урок 5 (test-cases)\Шаблон укр\qa-test-cases",
        "pr-summary": r"Урок 6 (pr-summary)\Шаблон укр\pr-summary",
        "code-review": r"Урок 7 (code-review)\Шаблон укр\code-review",
        "backend-testing": r"Урок 8 (back-testing)\Шаблон укр\backend-testing",
        "web-testing": r"Урок 9 (web-testing)\Шаблон укр\web-testing",
        "final-report": r"Урок 10.1 (fin-report)\Шаблон укр\final-report",
        "defect-analysis": r"Урок 10 (bug-analysis)\Шаблон укр\defect-analysis",
        "coverage-critic": r"Урок 11 (caverage)\Шаблон укр\coverage-critic",
    }
    n = 0
    for name, spec in CONTRACT["artifacts"].items():
        rel = SKILL_DIR.get(name)
        if not rel:
            continue
        src = os.path.join(LESSONS, rel, "references", spec["file_suffix"] + "-example.md")
        if os.path.isfile(src):
            shutil.copyfile(src, os.path.join(dst, f"{KEY}-{spec['file_suffix']}.md"))
            n += 1
    return n


def fail_ids(report):
    return {cid for sev, _, cid, _ in report.items if sev == "FAIL"}


def mutate(base, dst, suffix, fn):
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(base, dst)
    p = os.path.join(dst, f"{KEY}-{suffix}.md")
    with open(p, encoding="utf-8") as f:
        text = f.read()
    with open(p, "w", encoding="utf-8") as f:
        f.write(fn(text))
    return dst


def _dup_d1(text):
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if l.startswith("| D-1 |"):
            lines.insert(i + 1, l)
            break
    return "\n".join(lines)


def _bump_bullet_in(sec_prefix, delta=7):
    """Мутація: +delta до першого числового булета у секції, що починається з sec_prefix."""
    def fn(text):
        lines = text.splitlines()
        inb = False
        for i, l in enumerate(lines):
            if l.startswith(sec_prefix):
                inb = True
                continue
            if inb and l.startswith("## "):
                break
            m = re.match(r"^(\s*[-*].+?:\s*)(\d+)(\b.*)$", l)
            if inb and m:
                lines[i] = m.group(1) + str(int(m.group(2)) + delta) + m.group(3)
                break
        return "\n".join(lines)
    return fn


def _corrupt_da_cr_citation(text):
    """Спотворює заявлений у «Джерела» defect статус code-review (ловить D-5-клас)."""
    return re.sub(r"(code-review\s+`?TC-REQ-[\d.]+`?\s*—\s*`?)RUNTIME",
                  r"\1FAIL + RUNTIME", text, count=1)


# (назва, suffix-для-мутації або None, функція-мутація, режим, очікуваний FAIL-check)
NEG_CASES = [
    ("недозволений статус", "code-review",
     lambda t: t.replace("| FAIL + RUNTIME | [UI]", "| WRONGSTAT | [UI]", 1), "example", "cr_status_vocab"),
    ("сума підсумку", "code-review",
     lambda t: re.sub(r"Усього(\s*\|\s*)15", r"Усього\g<1>99", t, count=1), "example", "cr_bucket_sum"),
    ("нема секції", "code-review",
     lambda t: t.replace("## Результати", "## РезультатиБРОК", 1), "example", "required_section"),
    ("битий заголовок колонки", "code-review",
     lambda t: t.replace("Доказ у коді", "Доказ ABC", 1), "example", "table_columns"),
    ("дубль D-ID", "defect-analysis", _dup_d1, "example", "duplicate_id"),
    ("плейсхолдер (real)", None, None, "real", "placeholder_leak"),
    ("крос: к-сть REQ", "final-report",
     lambda t: t.replace("Усього вимог**: 18", "Усього вимог**: 99", 1), "example", "req_count_consistent"),
    ("крос: зайвий TC", "code-review",
     lambda t: t.replace("| TC-REQ-2.1.1 ",
                         "| TC-REQ-99.9.9 | fake | PASS | [UI] | `x` |\n| TC-REQ-2.1.1 ", 1),
     "example", "tc_set_equality"),
    ("голий FAIL (code-review)", "code-review",
     lambda t: t.replace("| FAIL + RUNTIME | [UI]", "| FAIL | [UI]", 1), "example", "cr_fail_na_carry_runtime"),
    ("backend scope [UI]", "backend-testing",
     lambda t: t.replace("| [Logs]", "| [UI]", 1), "example", "be_scope_backend_runtime"),
    ("нема scope-блоку (jira)", "context",
     lambda t: t.replace("Поза межами задачі", "Поза-межами-брок", 1), "example", "scope_block_present"),
    ("checklist items total", "checklist",
     lambda t: re.sub(r"Усього пунктів чекліста:\s*\d+", "Усього пунктів чекліста: 99", t), "example", "checklist_items_total"),
    ("req вплив поза тікетом", "requirements",
     lambda t: re.sub(r"(Вплив поза тікетом:\s*`?)\d+", r"\g<1>9", t, count=1), "example", "req_impact_outside"),
    ("pr к-сть файлів", "pr-summary",
     lambda t: re.sub(r"Змінених файлів:\s*\d+", "Змінених файлів: 99", t, count=1), "example", "pr_files_total"),
    ("tc без surface-тега", "test-cases",
     lambda t: t.replace("TC-REQ-2.1.1 [UI]:", "TC-REQ-2.1.1:", 1), "example", "tc_surface_tag"),
    ("fr §6 Усього багів", "final-report",
     lambda t: t.replace("**Усього**: 5", "**Усього**: 9", 1), "example", "fr_bugs_total"),
    ("critic якість %", "coverage-critic",
     lambda t: t.replace("`75%`", "`99%`", 1), "example", "cc_quality_pct"),
    ("critic результат аудиту", "coverage-critic",
     lambda t: t.replace("Результат аудиту:** `FAIL`", "Результат аудиту:** `BOGUS`", 1), "example", "cc_audit_result_vocab"),
    ("tc «додатково покрито» перелік", "test-cases",
     lambda t: re.sub(r"(додатково покритих іншими тест-кейсами:\s*)\d+",
                      lambda m: m.group(1) + "9", t, count=1), "example", "tc_additional_both_sources"),
    ("defect джерело vs code-review", "defect-analysis",
     _corrupt_da_cr_citation, "example", "da_sources_not_contradict"),
    ("крос §2: tc ↔ final-report", "final-report",
     _bump_bullet_in("## Тест-кейси"), "example", "tc_summary_match"),
    ("крос §4: backend ↔ final-report", "final-report",
     _bump_bullet_in("## Backend Testing", 9), "example", "runtime_summary_match"),
    ("битий формат дати", "code-review",
     lambda t: t.replace("Згенеровано: `2026-10-08`", "Згенеровано: `08.10.2026`", 1), "example", "date_format"),
    ("порушений порядок секцій", "code-review",
     lambda t: t.replace("## Результати", "@@T@@", 1).replace("## Знахідки", "## Результати", 1).replace("@@T@@", "## Знахідки", 1),
     "example", "section_order"),
    ("сума по поверхнях (runtime)", "code-review",
     lambda t: re.sub(r"(\| Усього\s+\| )17(\s+\|)", r"\g<1>99\g<2>", t, count=1), "example", "cr_surface_sum"),
    ("знахідка без картки", "code-review",
     lambda t: t.replace("### FAIL + RUNTIME: TC-REQ-2.1.1 [UI]", "### FAIL + RUNTIME: TC-REQ-2.1.9 [UI]", 1),
     "example", "cr_card_per_finding"),
    ("нелегальний мапінг статусу (backend)", "backend-testing",
     lambda t: t.replace("TC-REQ-11.1.1 [API]: FAIL + RUNTIME → FAIL CONFIRMED",
                         "TC-REQ-11.1.1 [API]: FAIL + RUNTIME → N/A CONFIRMED", 1), "example", "be_status_mapping"),
    ("RUNTIME не доїхав за поверхнею", "code-review",
     lambda t: re.sub(r"(TC-REQ-8\.1\.1[^\n]*?\| )\[UI\]", r"\g<1>[API]", t, count=1),
     "example", "runtime_routing_by_surface"),
    ("PASS протік у runtime", "code-review",
     lambda t: re.sub(r"(TC-REQ-2\.1\.1[^\n]*?\| )FAIL \+ RUNTIME(\s*\|)", r"\g<1>PASS\g<2>", t, count=1),
     "example", "cr_pass_closed"),
    ("Blocker протік у runtime", "code-review",
     lambda t: re.sub(r"(TC-REQ-7\.1\.1[^\n]*?\| )RUNTIME(\s*\|)", r"\g<1>Blocker\g<2>", t, count=1),
     "example", "cr_blocker_not_runtime"),
    ("картка backend без поля", "backend-testing",
     lambda t: t.replace("- **Джерело:**", "- **Джерельце:**", 1), "example", "be_card_fields"),
    ("картка web без поля", "web-testing",
     lambda t: t.replace("- **Джерело:**", "- **Джерельце:**", 1), "example", "web_card_fields"),
]


def main():
    E.setup_utf8()
    tmp = tempfile.mkdtemp(prefix="qa-lint-selftest-")
    base = os.path.join(tmp, "fixtures")
    n = build_fixtures(base)
    results = []

    # ── позитив ──
    rep, _, _ = lint.run(base, mode="example")
    pos_ok = not fail_ids(rep)
    results.append(("позитив: чисті еталони (0 FAIL)", pos_ok,
                    "" if pos_ok else f"несподівані FAIL: {sorted(fail_ids(rep))}"))

    # ── негатив ──
    for title, suffix, fn, mode, expect in NEG_CASES:
        if suffix is None:
            rep, _, _ = lint.run(base, mode=mode)  # плейсхолдери: чисті фікстури в real
        else:
            d = mutate(base, os.path.join(tmp, "neg"), suffix, fn)
            rep, _, _ = lint.run(d, mode=mode)
        got = fail_ids(rep)
        ok = expect in got
        results.append((f"негатив: {title} → {expect}", ok,
                        "" if ok else f"не спрацював; FAIL={sorted(got)}"))

    shutil.rmtree(tmp, ignore_errors=True)

    print(f"Фікстур зібрано: {n}/{len(CONTRACT['artifacts'])}\n")
    passed = 0
    for title, ok, note in results:
        print(f"[{'PASS' if ok else 'FAIL'}] {title}" + (f"  — {note}" if note else ""))
        passed += ok
    print(f"\n=== {passed}/{len(results)} кейсів пройдено ===")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    import sys
    sys.exit(main())

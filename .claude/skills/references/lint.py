# -*- coding: utf-8 -*-
"""QA pipeline linter — CLI + дискавері (Блок 2).

Запуск:  python lint.py <папка-прогону> [--mode example|real] [--no-info] [--artifact <назва>]

Знаходить файли артефактів `<KEY>-<suffix>.md` (найновіша версія -vN), звіряє
єдиний ключ задачі, парсить кожен і диспетчить у валідатори/чекер ланцюга
(підключаються блоками 3–4). Коди виходу: 0 — чисто, 1 — є FAIL.
"""

import argparse
import json
import os
import re
import sys

import lint_engine as E

HERE = os.path.dirname(os.path.abspath(__file__))
CONTRACT_PATH = os.path.join(HERE, "format-contract.json")


def load_contract(path=CONTRACT_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def discover(folder, contract):
    """{назва-артефакта: {path, key, version, file}} — лише найновіша версія кожного."""
    try:
        files = [f for f in os.listdir(folder) if f.lower().endswith(".md")]
    except OSError as e:
        raise SystemExit(f"Не можу прочитати папку: {folder} ({e})")
    found = {}
    for name, spec in contract["artifacts"].items():
        suf = spec["file_suffix"]
        rx = re.compile(r"^(.+)-" + re.escape(suf) + r"(?:-v(\d+))?\.md$")
        for f in files:
            m = rx.match(f)
            if not m:
                continue
            ver = int(m.group(2)) if m.group(2) else 1
            cur = found.get(name)
            if cur is None or ver > cur["version"]:
                found[name] = {"path": os.path.join(folder, f), "key": m.group(1),
                               "version": ver, "file": f}
    return found


def check_cross_file(found, contract, report):
    """cross_file: єдиний ключ задачі; перелік наявних/відсутніх артефактів (INFO)."""
    keys = {name: info["key"] for name, info in found.items()}
    distinct = sorted(set(keys.values()))
    if len(distinct) > 1:
        report.fail("pipeline", "ticket_key_consistent",
                    f"різні ключі задачі між файлами: {keys}")
    elif distinct:
        report.info("pipeline", "ticket_key_consistent", f"ключ задачі: {distinct[0]}")
    present = [n for n in contract["meta"]["pipeline_order"] if n in found]
    absent = [n for n in contract["meta"]["pipeline_order"] if n not in found]
    report.info("pipeline", "artifacts_present", f"знайдено: {', '.join(present) or '—'}")
    if absent:
        report.info("pipeline", "artifacts_absent", f"відсутні: {', '.join(absent)}")


def run(folder, mode="real", show_info=True, only=None):
    contract = load_contract()
    report = E.Report()
    found = discover(folder, contract)
    if not found:
        report.warn("pipeline", "no_artifacts", f"у папці не знайдено артефактів: {folder}")
        return report, contract, found

    check_cross_file(found, contract, report)

    # парсимо кожен знайдений артефакт
    parsed = {}
    for name, info in found.items():
        if only and name != only:
            continue
        text = open(info["path"], encoding="utf-8").read()
        parsed[name] = {"text": text, "sections": E.parse_sections(text), "info": info}

    # диспетч у валідатори (Блок 3) і чекер ланцюга (Блок 4) — підключаються, коли зʼявляться
    try:
        import lint_artifacts
        lint_artifacts.validate_all(parsed, contract, mode, report)
    except ImportError:
        for name, p in parsed.items():
            report.info(name, "parsed", f"секцій: {len(p['sections'])}")
    try:
        import lint_chain
        lint_chain.check_chain(parsed, contract, report)
    except ImportError:
        pass

    return report, contract, found


def main(argv=None):
    E.setup_utf8()
    ap = argparse.ArgumentParser(description="QA pipeline format linter")
    ap.add_argument("folder", help="папка прогону з файлами <KEY>-<suffix>.md")
    ap.add_argument("--mode", choices=["example", "real"], default="real",
                    help="example — шаблонні токени <...> дозволені; real — будь-який <...> це витік")
    ap.add_argument("--no-info", action="store_true", help="не показувати INFO")
    ap.add_argument("--artifact", default=None, help="лінтити лише один артефакт за назвою")
    args = ap.parse_args(argv)

    if not os.path.isdir(args.folder):
        print(f"Немає такої папки: {args.folder}")
        return 2
    report, _, _ = run(args.folder, mode=args.mode, show_info=not args.no_info, only=args.artifact)
    print(report.render(show_info=not args.no_info))
    return report.exit_code()


if __name__ == "__main__":
    sys.exit(main())

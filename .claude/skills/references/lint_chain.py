# -*- coding: utf-8 -*-
"""QA pipeline linter — чекер ланцюга (Блок 4).

Крос-артефактні перевірки: потік ID (сироти/зникнення), рівність множин,
крос-звірка лічби між артефактами, безперервність ⚠. Кожна перевірка працює
лише якщо потрібні артефакти присутні у прогоні.
"""

import re
import lint_engine as E

_REQ = r"(?<!-)REQ-\d+(?:\.\d+)*"
_TC = r"TC-REQ-\d+(?:\.\d+)+"
# ID самого структурного пункту — лише на початку рядка списку; згадки в тексті («Покриває також REQ-…») не рахуються
_STRUCT_ITEM = r"(?m)^\s*[-*]\s+(?:\[[ xX]\]\s+)?(" + _REQ + r")"


def _num(s):
    s = E.strip_md(s)
    return int(s) if re.fullmatch(r"\d+", s) else None


def _id_first(cell):
    m = re.search(r"(TC-REQ-\d+(?:\.\d+)+|REQ-\d+(?:\.\d+)*|D-\d+)", cell)
    return m.group(1) if m else None


def _col_ids(sections, section, col):
    tabs = E.tables_in(sections, section)
    if not tabs or col not in tabs[0]["header"]:
        return []
    ci = tabs[0]["header"].index(col)
    out = []
    for r in tabs[0]["rows"]:
        if ci < len(r):
            t = _id_first(E.strip_md(r[ci]))
            if t:
                out.append(t)
    return out


def _all_ids_in(p, section):
    """Усі TC/REQ-ID, що трапляються у будь-якій клітинці таблиці секції (ID-колонка + «Додатково покриває»)."""
    tabs = E.tables_in(p["sections"], section)
    ids = set()
    if tabs:
        for r in tabs[0]["rows"]:
            for cell in r:
                ids.update(re.findall(r"TC-REQ-\d+(?:\.\d+)+|REQ-\d+(?:\.\d+)*", E.strip_md(cell)))
    return ids


def _bullets(text):
    out = {}
    for line in text.splitlines():
        m = re.match(r"^\s*[-*]\s+(.+)$", line)
        if not m:
            continue
        s = m.group(1).replace("*", "").replace("`", "").strip()
        mm = re.match(r"^(.+?):\s*(\d+)\b", s)
        if mm:
            out[mm.group(1).strip()] = int(mm.group(2))
    return out


def _section_body(p, heading):
    s = E.find_section(p["sections"], heading)
    return "\n".join(s.body) if s else ""


def _summary_map(p, heading, value_header):
    """{мітка-рядка: число в колонці value_header} для підсумкової таблиці."""
    tabs = E.tables_in(p["sections"], heading)
    out = {}
    if not tabs:
        return out
    h = tabs[0]["header"]
    ci = h.index(value_header) if value_header in h else (len(h) - 1)
    for r in tabs[0]["rows"]:
        lbl = E.strip_md(r[0]) if r else ""
        v = _num(r[ci]) if ci < len(r) else None
        if lbl and v is not None:
            out[lbl] = v
    return out


def _check_markers_verbatim(tc, cr, report):
    """Кожен маркер «Додатково покриває: <ID> [тег]» із TC — дослівно, зі своїм префіксом, у рядку того ж TC."""
    markers, cur = {}, None
    for line in tc["text"].splitlines():
        m = re.match(r"^####\s+(" + _TC + r")", line)
        if m:
            cur = m.group(1)
            continue
        m = re.match(r"^####\s+(Додатково покриває:\s*" + _REQ + r"(?:\s*\[[^\]]+\])?)", line)
        if m and cur:
            markers.setdefault(cur, []).append(re.sub(r"\s+", " ", m.group(1)))
    tabs = E.tables_in(cr["sections"], "## Результати:")
    if not tabs or not {"ID", "Назва / пункт"} <= set(tabs[0]["header"]):
        return
    h = tabs[0]["header"]
    idi, ni = h.index("ID"), h.index("Назва / пункт")
    for r in tabs[0]["rows"]:
        if max(idi, ni) >= len(r):
            continue
        tid = _id_first(E.strip_md(r[idi]))
        cell = re.sub(r"\s+", " ", E.strip_md(r[ni]))
        miss = [k for k in markers.get(tid, []) if not re.search(re.escape(k) + r"(?![\d.])", cell)]
        if miss:
            report.fail("chain", "cr_markers_verbatim",
                        f"{tid}: у code-review немає дослівного маркера (префікс потрібен біля кожного ID): {miss}")


def check_chain(parsed, contract, report):
    A = "chain"

    # ── id_flow: рівність множин TC+структурні (test-cases ↔ code-review) ──
    if "qa-test-cases" in parsed and "code-review" in parsed:
        tc = parsed["qa-test-cases"]
        tcs = set(re.findall(r"(?m)^####\s+(" + _TC + r")", tc["text"]))
        struct = set(re.findall(_STRUCT_ITEM, _section_body(tc, "## Структурні пункти:")))
        universe = tcs | struct
        cr = set(_col_ids(parsed["code-review"]["sections"], "## Результати:", "ID"))
        missing = universe - cr
        extra = cr - universe
        if missing:
            report.fail(A, "tc_set_equality", f"у code-review бракує з test-cases: {sorted(missing)[:8]}")
        if extra:
            report.fail(A, "tc_set_equality", f"у code-review зайві ID (нема в test-cases): {sorted(extra)[:8]}")
        _check_markers_verbatim(tc, parsed["code-review"], report)

    # ── id_flow: сироти/покриття REQ у checklist ──
    # checklist нумерує атомарні перевірки дрібніше (REQ-N.M), тож інваріант —
    # батьківська вимога REQ-N має існувати в requirements; і кожна вимога має зʼявитись.
    if "requirements-grooming" in parsed and "qa-checklist" in parsed:
        rq = set(re.findall(_REQ, _section_body(parsed["requirements-grooming"], "## Вимоги:")))
        cl = set(re.findall(_REQ, parsed["qa-checklist"]["text"]))

        def _parent(t):
            return "REQ-" + t.split("-", 1)[1].split(".")[0]

        orphans = sorted({c for c in cl if _parent(c) not in rq})
        if orphans:
            report.fail(A, "checklist_req_orphan", f"checklist: REQ без батьківської вимоги: {orphans[:8]}")
        toplevel = {t for t in rq if re.fullmatch(r"REQ-\d+", t)}
        gap = sorted(t for t in toplevel if t not in cl)
        if gap:
            report.fail(A, "req_full_coverage_checklist", f"вимоги не зʼявились у checklist: {gap[:8]}")

    # ── id_flow: RTM ↔ requirements ──
    if "requirements-grooming" in parsed and "coverage-critic" in parsed:
        rq = set(re.findall(_REQ, _section_body(parsed["requirements-grooming"], "## Вимоги:")))
        rtm = set(_col_ids(parsed["coverage-critic"]["sections"], "## Матриця покриття фічі (RTM):", "REQ"))
        extra = rtm - rq
        missing = rq - rtm
        if extra:
            report.warn(A, "rtm_row_per_req", f"RTM має рядки на REQ поза requirements: {sorted(extra)[:8]}")
        if missing:
            report.fail(A, "rtm_row_per_req", f"RTM без рядка для REQ: {sorted(missing)[:8]}")

    # ── count: д-id підмножина defect ──
    if "defect-analysis" in parsed:
        d_set = set(_col_ids(parsed["defect-analysis"]["sections"], "## Результати:", "ID"))
        if "final-report" in parsed:
            fr = set(_col_ids(parsed["final-report"]["sections"], "## Аналіз дефектів:", "D-ID"))
            if fr - d_set:
                report.fail(A, "d_minted_in_defect", f"final-report §8 має D-ID поза defect-analysis: {sorted(fr - d_set)}")

    # ── count: к-сть REQ узгоджена ──
    nums = {}
    if "qa-checklist" in parsed:
        nums["checklist"] = _summary_map(parsed["qa-checklist"], "## Підсумок покриття:", "Вимог").get("Усього вимог")
    if "final-report" in parsed:
        nums["final-report"] = _bullets(_section_body(parsed["final-report"], "## Покриття вимог:")).get("Усього вимог")
    if "coverage-critic" in parsed:
        nums["critic"] = _summary_map(parsed["coverage-critic"], "### Підсумок покриття:", "Вимог").get("Усього")
    vals = {k: v for k, v in nums.items() if v is not None}
    if len(set(vals.values())) > 1:
        report.fail(A, "req_count_consistent", f"різна к-сть вимог між артефактами: {vals}")

    # ── count: бакети покриття checklist ↔ final-report §1 ──
    if "qa-checklist" in parsed and "final-report" in parsed:
        cl = _summary_map(parsed["qa-checklist"], "## Підсумок покриття:", "Вимог")
        fr = _bullets(_section_body(parsed["final-report"], "## Покриття вимог:"))
        for b in ("Прямо покрито", "Покрито через", "Частково покрито", "Не покрито"):
            if b in cl and b in fr and cl[b] != fr[b]:
                report.fail(A, "coverage_buckets_match", f"бакет «{b}»: checklist {cl[b]} ≠ final-report {fr[b]}")

    # ── count: code-review підсумок ↔ final-report §3 ──
    if "code-review" in parsed and "final-report" in parsed:
        cr = _summary_map(parsed["code-review"], "### Підсумок проходження", "Усього")
        fr = _bullets(_section_body(parsed["final-report"], "## Code Review:"))
        for st in ("PASS", "FAIL", "RUNTIME", "N/A", "Blocker"):
            if st in cr and st in fr and cr[st] != fr[st]:
                report.fail(A, "cr_summary_match", f"code-review статус «{st}»: {cr[st]} ≠ final-report §3 {fr[st]}")

    # ── count: defect підсумок ↔ final-report §8 ──
    if "defect-analysis" in parsed and "final-report" in parsed:
        da = _bullets(_section_body(parsed["defect-analysis"], "## Підсумок:"))
        fr = _bullets(_section_body(parsed["final-report"], "## Аналіз дефектів:"))
        for k in ("Унікальних дефектів", "FAIL CONFIRMED", "FAIL REJECTED", "BLOCKED"):
            if k in da and k in fr and da[k] != fr[k]:
                report.fail(A, "defect_summary_match", f"дефекти «{k}»: defect-analysis {da[k]} ≠ final-report §8 {fr[k]}")

    # ── status_routing: NEED BROWSER backend → web ──
    if "backend-testing" in parsed and "web-testing" in parsed:
        be_res = E.tables_in(parsed["backend-testing"]["sections"], "## Результати:")
        nb = set()
        if be_res:
            h = be_res[0]["header"]
            idc = h.index("ID") if "ID" in h else 0
            for r in be_res[0]["rows"]:
                if "NEED BROWSER" in " ".join(r):
                    tok = _id_first(E.strip_md(r[idc])) if idc < len(r) else None
                    if tok:
                        nb.add(tok)
        web_ids = set(_col_ids(parsed["web-testing"]["sections"], "## Результати:", "ID"))
        missing = sorted(nb - web_ids)
        if missing:
            report.fail(A, "need_browser_backend_to_web", f"NEED BROWSER з backend не зʼявились у web: {missing}")

    # ── status_routing: RUNTIME їде в backend/web за surface-тегом; PASS/Blocker у runtime не течуть ──
    if "code-review" in parsed:
        G = contract["globals"]
        be_tags = set(G.get("backend_surface_tags", []))
        web_tags = set(G.get("web_surface_tags", []))
        be_present = _all_ids_in(parsed["backend-testing"], "## Результати:") if "backend-testing" in parsed else None
        web_present = _all_ids_in(parsed["web-testing"], "## Результати:") if "web-testing" in parsed else None
        runtime_present = (be_present or set()) | (web_present or set())
        cr_tabs = E.tables_in(parsed["code-review"]["sections"], "## Результати:")
        if cr_tabs:
            h = cr_tabs[0]["header"]
            idi = h.index("ID") if "ID" in h else 0
            sti = h.index("Статус") if "Статус" in h else 2
            pvi = h.index("Поверхня") if "Поверхня" in h else None
            for r in cr_tabs[0]["rows"]:
                rid = _id_first(E.strip_md(r[idi])) if idi < len(r) else None
                if not rid:
                    continue
                st = E.strip_md(r[sti]) if sti < len(r) else ""
                surf = E.strip_md(r[pvi]) if pvi is not None and pvi < len(r) else ""
                tags = set(re.findall(r"\[[^\]]+\]", surf))
                if "RUNTIME" in st:
                    for tag in tags:
                        if tag in be_tags and be_present is not None and rid not in be_present:
                            report.fail(A, "runtime_routing_by_surface", f"{rid} {tag} (RUNTIME) не доїхав у backend")
                        if tag in web_tags and web_present is not None and rid not in web_present:
                            report.fail(A, "runtime_routing_by_surface", f"{rid} {tag} (RUNTIME) не доїхав у web")
                elif st == "PASS":
                    if rid in runtime_present:
                        report.fail(A, "cr_pass_closed", f"{rid} має статус PASS, але зʼявився у runtime")
                elif st.startswith("Blocker"):
                    if rid in runtime_present:
                        report.fail(A, "cr_blocker_not_runtime", f"{rid} має статус Blocker, але зʼявився у runtime")

    # ── da_sources_not_contradict: статус у «Джерела» defect == фактичному в code-review (ловить D-5) ──
    if "defect-analysis" in parsed and "code-review" in parsed:
        cr_tabs = E.tables_in(parsed["code-review"]["sections"], "## Результати:")
        cr_map = {}
        if cr_tabs:
            h = cr_tabs[0]["header"]
            idi = h.index("ID") if "ID" in h else 0
            sti = h.index("Статус") if "Статус" in h else 2
            for r in cr_tabs[0]["rows"]:
                if idi < len(r) and sti < len(r):
                    tok = _id_first(E.strip_md(r[idi]))
                    if tok:
                        cr_map[tok] = E.strip_md(r[sti])
        dtab = E.tables_in(parsed["defect-analysis"]["sections"], "## Результати:")
        if dtab and "Джерела" in dtab[0]["header"]:
            sri = dtab[0]["header"].index("Джерела")
            for r in dtab[0]["rows"]:
                if sri >= len(r):
                    continue
                cell = E.strip_md(r[sri])
                for cid, cst in re.findall(r"code-review\s+(TC-REQ-\d+(?:\.\d+)+|REQ-\d+(?:\.\d+)*)\s*[—-]\s*([A-ZА-Я/ +]+?)(?:[;(]|$)", cell):
                    cst = cst.strip()
                    if cid in cr_map and cr_map[cid] != cst:
                        report.fail(A, "da_sources_not_contradict",
                                    f"defect: code-review {cid} заявлено «{cst}», фактично «{cr_map[cid]}»")

    # ── count: §2/§4/§5 final-report ↔ джерела (щоб сам лінтер звіряв, не лише генератор) ──
    if "qa-test-cases" in parsed and "final-report" in parsed:
        tc = _bullets(_section_body(parsed["qa-test-cases"], "## Підсумок тест-кейсів:"))
        fr = _bullets(_section_body(parsed["final-report"], "## Тест-кейси та структурні пункти:"))
        for k in set(tc) & set(fr):
            if tc[k] != fr[k]:
                report.fail(A, "tc_summary_match", f"§2 «{k}»: test-cases {tc[k]} ≠ final-report {fr[k]}")
    if "final-report" in parsed:
        for nm, sec in (("backend-testing", "## Backend Testing:"), ("web-testing", "## Web Testing:")):
            if nm in parsed:
                src = _summary_map(parsed[nm], "### Підсумок проходження", "Усього")
                frb = _bullets(_section_body(parsed["final-report"], sec))
                for k in set(src) & set(frb):
                    if src[k] != frb[k]:
                        report.fail(A, "runtime_summary_match", f"{sec} «{k}»: {nm} {src[k]} ≠ final-report {frb[k]}")

    # ── markers: безперервність ⚠ (requirements → checklist) ──
    if "requirements-grooming" in parsed and "qa-checklist" in parsed:
        def marked(text):
            out = set()
            for line in text.splitlines():
                if "⚠" in line:
                    out.update(re.findall(_REQ, line))
            return out
        rq_m = marked(_section_body(parsed["requirements-grooming"], "## Вимоги:"))
        cl_m = marked(parsed["qa-checklist"]["text"])
        lost = rq_m - cl_m
        if lost:
            report.warn(A, "unreconciled_continuity", f"маркер ⚠ не донесено у checklist: {sorted(lost)}")

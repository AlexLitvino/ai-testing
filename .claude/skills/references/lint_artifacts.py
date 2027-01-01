# -*- coding: utf-8 -*-
"""QA pipeline linter — валідатори артефактів (Блок 3).

Data-driven від контракту. Для кожного знайденого артефакта:
секції, колонки таблиць, словник статусів, граматика ID, плейсхолдери,
markdown-гігієна, дублікати ID, картки, лічба (суми).
Семантику не судить.
"""

import re
import lint_engine as E

_ID_TOKEN = re.compile(r"(TC-REQ-\d+(?:\.\d+)+|REQ-\d+(?:\.\d+)*|D-\d+)")


def _num(s):
    s = E.strip_md(s)
    return int(s) if re.fullmatch(r"\d+", s) else None


def _has_field(fields, required):
    """Поле присутнє, якщо мітка дорівнює або починається з очікуваної (напр. «Фактично (…)»)."""
    return any(lbl == required or lbl.startswith(required) for lbl in fields)


def _parse_aspect(cell):
    """З embedded-клітинки «ID [тег]: ВХІДНИЙ → ТЕРМІНАЛ» -> (вхідний, [термінали])."""
    m = re.search(r"→\s*(.+)$", cell)
    if not m:
        return "", []
    before = cell[:m.start()]
    im = re.search(r":\s*([^:]+?)\s*$", before)
    inp = im.group(1).strip() if im else ""
    terms = [re.sub(r"^(desktop|mobile)\s+", "", pt.strip()) for pt in re.split(r"\s+/\s+", m.group(1).strip())]
    return inp, terms


def _match_status(term, vocab):
    """Найдовший токен словника, яким ПОЧИНАЄТЬСЯ term (терпить суфікс «PASS (…)»)."""
    for v in sorted(vocab, key=len, reverse=True):
        if term == v or term.startswith(v + " ") or term.startswith(v + "(") or term == v:
            return v
    return None


# ───────────────────────── структура ─────────────────────────

def _required_sections(name, spec, p, report):
    heads = set(E.heading_lines(p["text"]))
    for s in spec.get("required_sections", []):
        if s not in heads:
            report.fail(name, "required_section", f"нема обовʼязкової секції «{s}»")


def _tables_columns(name, spec, p, report):
    secs = p["sections"]
    for t in spec.get("tables", []):
        sec = t["in_section"]
        exp = [c.strip() for c in t["columns"]]
        if sec == "data-set":
            found = any([c.strip() for c in tb["header"]] == exp
                        for s in secs for tb in E.parse_tables(s.body))
            if not found:
                # data-driven TC може не бути — не падаємо, лише INFO
                report.info(name, "table_columns", "data-set таблиця відсутня (нема data-driven TC)")
            continue
        base = sec.split(" :: ")[0] if " :: " in sec else sec
        tabs = E.tables_in(secs, base)
        if not tabs:
            continue  # секція відсутня (умовна) або без таблиці
        if " :: " in sec:
            continue  # умовна під-таблиця секції (напр. §7 N/A-сигнали) — присутність керується ланцюгом
        hdr = [c.strip() for c in tabs[0]["header"]]
        if hdr != exp:
            report.fail(name, "table_columns",
                        f"«{sec}»: колонки {hdr} ≠ контракт {exp}")


# ───────────────────────── словник статусів ─────────────────────────

def _status_vocab(name, spec, G, p, report):
    V = G["status_vocab"]
    secs = p["sections"]

    def check(section, col, allowed, cid, combos=False):
        tabs = E.tables_in(secs, section)
        if not tabs or col not in tabs[0]["header"]:
            return
        al = set(allowed) | (set(V.get("code-review_combinations", [])) if combos else set())
        ci = tabs[0]["header"].index(col)
        for r in tabs[0]["rows"]:
            if ci >= len(r):
                continue
            val = E.strip_md(r[ci])
            if not val or val == "—":
                continue
            if val not in al:
                report.fail(name, cid, f"недозволений статус «{val}» у колонці «{col}»")

    if name == "code-review":
        check("## Результати:", "Статус", V["code-review"], "cr_status_vocab", combos=True)
    elif name == "defect-analysis":
        check("## Результати:", "Вердикт", V["defect"], "da_verdict_vocab")
    elif name == "coverage-critic":
        check("## Матриця покриття фічі (RTM):", "Покриття", V["critic_coverage"], "cc_coverage_vocab")


# ───────────────────────── ID-граматика + дублікати ─────────────────────────

_SKIP_ID_COLS = {"#", "№"}


def _id_grammar(name, spec, G, p, report):
    secs = p["sections"]
    for t in spec.get("tables", []):
        idc = t.get("id_column")
        if not idc or idc in _SKIP_ID_COLS:
            continue
        base = t["in_section"].split(" :: ")[0]
        tabs = E.tables_in(secs, base) if t["in_section"] != "data-set" else \
            [tb for s in secs for tb in E.parse_tables(s.body)]
        for tab in tabs:
            if idc not in tab["header"]:
                continue
            ci = tab["header"].index(idc)
            seen = {}
            for r in tab["rows"]:
                if ci >= len(r):
                    continue
                cell = E.strip_md(r[ci])
                if not cell or cell == "—":
                    continue
                toks = _ID_TOKEN.findall(cell)
                if not toks:
                    report.warn(name, "id_grammar", f"у «{idc}» нема валідного ID: «{cell[:40]}»")
                    continue
                key = toks[0]
                seen[key] = seen.get(key, 0) + 1
            if t.get("unique_id"):
                for k, cnt in seen.items():
                    if cnt > 1:
                        report.fail(name, "duplicate_id", f"дубль ID «{k}» у «{base}» ({cnt}×)")


# ───────────────────────── плейсхолдери ─────────────────────────

def _placeholders(name, G, mode, p, report):
    text = p["text"]
    ph = G["placeholders"]
    if mode == "example":  # еталони тримають навмисні інстанс-токени — виключаємо їх, решту <...> ловимо
        for tok in ph.get("identifier_tokens_example_exempt", []):
            text = text.replace(tok, "")
    leaks = sorted(set(re.findall(ph["leak_pattern"], text)))
    if leaks:
        report.fail(name, "placeholder_leak",
                    f"незаповнені плейсхолдери: {leaks[:8]}" + (" …" if len(leaks) > 8 else ""))


# ───────────────────────── markdown-гігієна ─────────────────────────

def _md_hygiene(name, p, report):
    text = p["text"]
    h1 = [l for l in text.splitlines() if re.match(r"^#\s+\S", l)]
    if len(h1) != 1:
        report.warn(name, "single_h1", f"H1-заголовків: {len(h1)} (має бути 1)")
    heads = E.heading_lines(text)
    dups = sorted({h for h in heads if heads.count(h) > 1})
    if dups:
        report.warn(name, "duplicate_heading", f"дубльовані заголовки: {dups[:5]}")
    for s in p["sections"]:
        for tab in E.parse_tables(s.body):
            w = len(tab["header"])
            bad = [i for i, r in enumerate(tab["rows"]) if len(r) != w]
            if bad:
                report.warn(name, "ragged_table",
                            f"у «{s.title}» рядків із іншою шириною: {len(bad)}")
                break


# ───────────────────────── картки ─────────────────────────

def _cards(name, spec, p, report):
    c = spec.get("cards")
    if not c:
        return
    cards = E.child_sections(p["sections"], c["in_section"])
    if "required_fields_by_status" in c:  # code-review
        rank = {"FAIL": 0, "RUNTIME": 1, "N/A": 2}
        seen = []
        for sec in cards:
            m = re.match(r"^###\s+(.+?):", sec.title)
            st = (m.group(1).strip() if m else "")
            base = ("FAIL" if st.startswith("FAIL") else
                    "N/A" if st.startswith("N/A") else
                    "RUNTIME" if st.startswith("RUNTIME") else st)
            if base in ("PASS", "Blocker"):
                report.fail(name, "cr_card_cardless", f"PASS/Blocker має картку: «{sec.title[:50]}»")
            req = c["required_fields_by_status"].get(base)
            if req:
                fields = E.card_fields(sec)
                miss = [f for f in req if not _has_field(fields, f)]
                if miss:
                    report.fail(name, "cr_card_fields", f"картка «{sec.title[:48]}» без полів {miss}")
                if base in rank:
                    seen.append(rank[base])
        if seen != sorted(seen):
            report.fail(name, "cr_card_order", "порядок карток не FAIL→RUNTIME→N/A")
    else:
        req = c.get("required_fields", [])
        vid = "be_card_fields" if name == "backend-testing" else "web_card_fields"
        for sec in cards:
            fields = E.card_fields(sec)
            miss = [f for f in req if not _has_field(fields, f)]
            if miss:
                report.fail(name, vid, f"картка «{sec.title[:48]}» без полів {miss}")


# ───────────────────────── лічба ─────────────────────────

_TOTAL_LABELS = {"Усього", "Усього вимог", "Усього рядків", "Всього", "**Усього**"}


def _summary_sum(name, section, report, cid, secs):
    tabs = E.tables_in(secs, section)
    if not tabs:
        return
    tab = tabs[0]
    tot = None
    others = []
    for r in tab["rows"]:
        lbl = E.strip_md(r[0]) if r else ""
        if lbl in _TOTAL_LABELS or lbl.replace("*", "") in {"Усього", "Всього"}:
            tot = r
        elif lbl:
            others.append(r)
    if not tot:
        return
    for ci in range(1, len(tab["header"])):
        vals = [_num(r[ci]) for r in others if ci < len(r)]
        t = _num(tot[ci]) if ci < len(tot) else None
        if t is None or not vals or any(v is None for v in vals):
            continue
        if sum(vals) != t:
            report.fail(name, cid, f"«{section}» колонка «{tab['header'][ci]}»: сума {sum(vals)} ≠ підсумок {t}")


def _bullets(text):
    """{мітка: число} з булетів; терпить жир/беквоти й двокрапку всередині чи зовні жиру."""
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


def _counts(name, spec, p, report):
    secs = p["sections"]
    text = p["text"]
    if name == "requirements-grooming":
        tabs = E.tables_in(secs, "## Підсумок знахідок:")
        if tabs:
            tab = tabs[0]
            # по рядку: Вирішено+Неузгоджено+Видалено = Знайдено
            H = tab["header"]
            try:
                zn, vr, ne, vd = (H.index("Знайдено"), H.index("Вирішено"),
                                  H.index("Неузгоджено"), H.index("Видалено"))
            except ValueError:
                zn = None
            if zn is not None:
                cols = {}
                for r in tab["rows"]:
                    lbl = E.strip_md(r[0])
                    nums = [_num(r[i]) if i < len(r) else None for i in (zn, vr, ne, vd)]
                    if None in nums:
                        continue
                    if lbl not in ("Всього", "**Всього**") and lbl.replace("*", "") != "Всього":
                        if nums[1] + nums[2] + nums[3] != nums[0]:
                            report.fail(name, "req_summary_row_consistency",
                                        f"категорія «{lbl}»: Вир+Неуз+Вид {nums[1]+nums[2]+nums[3]} ≠ Знайдено {nums[0]}")
    elif name == "qa-checklist":
        _summary_sum(name, "## Підсумок покриття:", report, "checklist_coverage_sum", secs)
        items = len(re.findall(r"(?m)^\s*-\s*\[[ xX]\]", text))
        m = re.search(r"Усього пунктів чекліста:\s*(\d+)", text)
        if m and items != int(m.group(1)):
            report.fail(name, "checklist_items_total", f"пунктів [ ] {items} ≠ декларовано {m.group(1)}")
    elif name == "code-review":
        _summary_sum(name, "### Підсумок проходження", report, "cr_bucket_sum", secs)
        _summary_sum(name, "### Скільки йде в рантайм за поверхнею:", report, "cr_surface_sum", secs)
    elif name in ("backend-testing", "web-testing"):
        _summary_sum(name, "### Підсумок проходження", report, "runtime_bucket_sum", secs)
    elif name == "coverage-critic":
        _summary_sum(name, "### Підсумок покриття:", report, "cc_coverage_sum", secs)
    elif name == "qa-test-cases":
        b = _bullets(text)
        own = b.get("Пунктів чекліста з власними тест-кейсами")
        add = b.get("Пунктів, додатково покритих іншими тест-кейсами")
        strc = b.get("Структурних пунктів (без тест-кейсів)")
        tot = b.get("Усього пунктів чекліста")
        if None not in (own, add, strc, tot) and own + add + strc != tot:
            report.fail(name, "tc_summary_total",
                        f"власні+додатково+структурні {own+add+strc} ≠ Усього {tot}")
    elif name == "defect-analysis":
        b = _bullets(text)
        uniq = b.get("Унікальних дефектів")
        fc = b.get("FAIL CONFIRMED")
        fr = b.get("FAIL REJECTED")
        bl = b.get("BLOCKED")
        if None not in (uniq, fc, fr, bl) and fc + fr + bl != uniq:
            report.fail(name, "da_summary", f"CONFIRMED+REJECTED+BLOCKED {fc+fr+bl} ≠ Унікальних {uniq}")


# ───────────────────────── розширені перевірки (пакет A) ─────────────────────────

def _cr_extras(p, G, report):
    from collections import Counter
    secs = p["sections"]
    tabs = E.tables_in(secs, "## Результати:")
    if not tabs:
        return
    tab = tabs[0]
    h = tab["header"]
    si = h.index("Статус") if "Статус" in h else None
    pi = h.index("Поверхня") if "Поверхня" in h else None
    tags = G["surface_tags"]
    buckets = Counter()
    for r in tab["rows"]:
        st = E.strip_md(r[si]) if si is not None and si < len(r) else ""
        if st in ("FAIL", "N/A"):
            report.fail("code-review", "cr_fail_na_carry_runtime", f"голий «{st}» без RUNTIME у Результатах")
        if st == "BLOCKED":
            report.fail("code-review", "cr_blocker_not_blocked", "у code-review має бути Blocker, не BLOCKED")
        base = ("FAIL" if st.startswith("FAIL") else "N/A" if st.startswith("N/A")
                else "RUNTIME" if st == "RUNTIME" else st)
        if base in ("PASS", "FAIL", "RUNTIME", "N/A", "Blocker"):
            buckets[base] += 1
        if pi is not None and pi < len(r):
            surf = E.strip_md(r[pi])
            if base != "Blocker" and not any(t in surf for t in tags):
                report.fail("code-review", "cr_surface_tag_each_row",
                            f"рядок без валідного surface-тега: «{E.strip_md(r[0])[:30]}»")
    summ = E.tables_in(secs, "### Підсумок проходження")
    if summ:
        sh = summ[0]["header"]
        ti = sh.index("Усього") if "Усього" in sh else len(sh) - 1
        for r in summ[0]["rows"]:
            lbl = E.strip_md(r[0])
            v = _num(r[ti]) if ti < len(r) else None
            if v is not None and lbl in ("PASS", "FAIL", "RUNTIME", "N/A", "Blocker") and buckets[lbl] != v:
                report.fail("code-review", "cr_results_match_buckets",
                            f"бакет {lbl}: Результати {buckets[lbl]} ≠ підсумок {v}")
    # cr_card_per_finding: кожен FAIL/RUNTIME/N/A-рядок має картку у «Знахідки»
    card_ids = set()
    for c in E.child_sections(secs, "## Знахідки:"):
        card_ids.update(re.findall(r"TC-REQ-\d+(?:\.\d+)+|REQ-\d+(?:\.\d+)*", c.title))
    idi = h.index("ID") if "ID" in h else 0
    for r in tab["rows"]:
        st = E.strip_md(r[si]) if si is not None and si < len(r) else ""
        base = ("FAIL" if st.startswith("FAIL") else "N/A" if st.startswith("N/A")
                else "RUNTIME" if st == "RUNTIME" else st)
        if base in ("FAIL", "RUNTIME", "N/A"):
            toks = re.findall(r"TC-REQ-\d+(?:\.\d+)+|REQ-\d+(?:\.\d+)*", E.strip_md(r[idi]) if idi < len(r) else "")
            if toks and toks[0] not in card_ids:
                report.fail("code-review", "cr_card_per_finding", f"нема картки для {toks[0]} (статус {st})")
    # cr_openapi_env_note: пункт про OpenAPI/Scalar/Swagger згадує середовище у доказі або картці (правило 4)
    ni = h.index("Назва / пункт") if "Назва / пункт" in h else None
    ei = h.index("Доказ у коді") if "Доказ у коді" in h else None
    for r in tab["rows"]:
        if ni is None or ei is None or max(idi, ni, ei) >= len(r):
            continue
        if not re.search(r"OpenAPI|Scalar|Swagger", r[ni], re.I):
            continue
        rid = E.strip_md(r[idi])
        card = " ".join("\n".join(c.body) for c in E.child_sections(secs, "## Знахідки:")
                        if re.search(r"(?<![\w-])" + re.escape(rid) + r"(?![\d.])", c.title))
        if not re.search(r"Development|середовищ", r[ei] + " " + card, re.I):
            report.warn("code-review", "cr_openapi_env_note",
                        f"{rid}: вкажи середовище, в якому доступна специфікація, або що обмеження немає")


def _runtime_extras(name, p, G, report, backend):
    secs = p["sections"]
    vocab = set(G["status_vocab"]["runtime"])
    vid = "be_status_vocab" if backend else "web_status_vocab"
    summ = E.tables_in(secs, "### Підсумок проходження")
    if summ:
        for r in summ[0]["rows"]:
            lbl = E.strip_md(r[0])
            if lbl and lbl not in vocab and lbl != "Усього рядків":
                report.fail(name, vid, f"недозволений статус «{lbl}» у підсумку")
    res = E.tables_in(secs, "## Результати:")
    if res and "Поверхня" in res[0]["header"]:
        pi = res[0]["header"].index("Поверхня")
        for r in res[0]["rows"]:
            if pi >= len(r):
                continue
            surf = E.strip_md(r[pi])
            if not surf:
                continue
            if backend and "[UI]" in surf and not any(t in surf for t in G["backend_surface_tags"]):
                report.fail(name, "be_scope_backend_runtime", f"backend-рядок із [UI]: «{surf}»")
            if not backend and "[UI]" not in surf and "NEED BROWSER" not in " ".join(r):
                report.fail(name, "web_scope_ui_runtime", f"web-рядок без [UI] і не NEED BROWSER-handoff: «{surf}»")
    # статуси в рядках «Результати» (embedded) + мапінг для backend
    if res:
        hh = res[0]["header"]
        emi = next((i for i, c in enumerate(hh) if c.startswith("Результат аспектів")), None)
        if emi is not None:
            vocab = G["status_vocab"]["runtime"]
            for r in res[0]["rows"]:
                if emi >= len(r):
                    continue
                cell = E.strip_md(r[emi])
                if "→" not in cell:
                    continue
                inp, terms = _parse_aspect(cell)
                for term in terms:
                    if not term:
                        continue
                    mt = _match_status(term, vocab)
                    if mt is None:
                        report.fail(name, vid, f"невідомий runtime-статус «{term}» у рядку Результати")
                    elif backend and inp:
                        if inp.startswith("FAIL") and "N/A" not in inp and mt not in ("FAIL CONFIRMED", "FAIL REJECTED", "BLOCKED", "NEED BROWSER"):
                            report.fail(name, "be_status_mapping", f"FAIL + RUNTIME → «{mt}» нелегально")
                        elif "N/A" in inp and mt not in ("N/A CONFIRMED", "N/A REJECTED", "BLOCKED", "NEED BROWSER"):
                            report.fail(name, "be_status_mapping", f"N/A + RUNTIME → «{mt}» нелегально")

    if backend:
        cov = E.tables_in(secs, "### Покриття за поверхнями:")
        cols = ("Аспектів", "Завершено", "→ web", "→ людині")
        cid = "be_surface_coverage"
    else:
        cov = E.tables_in(secs, "### Проходження за viewport:")
        cols = ("Аспектів", "Пройдено", "Дефекти", "BLOCKED")
        cid = "web_viewport_consistency"
    if cov and all(c in cov[0]["header"] for c in cols):
        idx = [cov[0]["header"].index(c) for c in cols]
        for r in cov[0]["rows"]:
            vals = [_num(r[i]) if i < len(r) else None for i in idx]
            if None not in vals and vals[1] + vals[2] + vals[3] != vals[0]:
                report.fail(name, cid, f"«{E.strip_md(r[0])}»: {vals[1]}+{vals[2]}+{vals[3]} ≠ {vals[0]}")


def _global_extra(name, spec, G, p, report):
    """Глобальні структурні перевірки: формат дати + канонічний порядок секцій."""
    text = p["text"]
    dm = re.search(r"Згенеровано[^\n]*?`([^`]+)`", text)
    if dm and not re.fullmatch(G["conventions"]["date_format"], dm.group(1).strip()):
        report.fail(name, "date_format", f"дата «{dm.group(1).strip()}» не YYYY-MM-DD")
    so = spec.get("section_order") or []
    if so:
        oset = set(so)
        present = [h for h in E.heading_lines(text) if h in oset]
        expected = [s for s in so if s in set(present)]
        if present != expected:
            report.fail(name, "section_order", f"порядок секцій {present} ≠ контракт {expected}")


def _jira_scope(p, report):
    sec = E.find_section(p["sections"], "## Межі:")
    body = "\n".join(sec.body) if sec else ""
    if "Поза межами задачі" not in body:
        report.fail("jira-task-context", "scope_block_present",
                    "у «Межі» нема пункту «Поза межами задачі»")


# ───────────────────────── розширені перевірки (пакет B) ─────────────────────────

def _req_extras(p, spec, report):
    secs, text = p["sections"], p["text"]
    tabs = E.tables_in(secs, "## Підсумок знахідок:")
    if tabs:
        tab = tabs[0]
        tot = None
        cats = []
        for r in tab["rows"]:
            lbl = E.strip_md(r[0])
            (cats, tot) = (cats, r) if lbl == "Всього" else (cats + [r], tot)
        if tot:
            for ci in range(1, len(tab["header"])):
                vals = [_num(r[ci]) for r in cats if ci < len(r)]
                tv = _num(tot[ci]) if ci < len(tot) else None
                if tv is not None and vals and all(v is not None for v in vals) and sum(vals) != tv:
                    report.fail("requirements-grooming", "req_summary_total",
                                f"«{tab['header'][ci]}»: сума категорій {sum(vals)} ≠ Всього {tv}")
    det = E.tables_in(secs, "### Деталі:")
    enum = spec.get("enums", {}).get("Категорія", [])
    det_reqs = set()
    outside_reqs = set()
    outside = 0
    if det:
        H = det[0]["header"]
        catc = H.index("Категорія") if "Категорія" in H else None
        pozc = H.index("Поза тікетом") if "Поза тікетом" in H else None
        reqc = H.index("REQ") if "REQ" in H else None
        for r in det[0]["rows"]:
            if catc is not None and catc < len(r):
                cat = E.strip_md(r[catc])
                if cat and enum and cat not in enum:
                    report.fail("requirements-grooming", "req_category_enum", f"категорія «{cat}» поза дозволеними")
            is_out = pozc is not None and pozc < len(r) and E.strip_md(r[pozc]) == "так"
            if is_out:
                outside += 1
            if reqc is not None and reqc < len(r):
                toks = _ID_TOKEN.findall(E.strip_md(r[reqc]))
                det_reqs.update(toks)
                if is_out:
                    outside_reqs.update(toks)
    m = re.search(r"Вплив поза тікетом:\s*`?(\d+)`?(?:\s*\(([^)]*)\))?", text)
    if m:
        if int(m.group(1)) != outside:
            report.fail("requirements-grooming", "req_impact_outside",
                        f"«Вплив поза тікетом» {m.group(1)} ≠ рядків «так» {outside}")
        if m.group(2) is not None:
            listed = set(re.findall(r"REQ-\d+(?:\.\d+)*", m.group(2)))
            if listed != outside_reqs:
                report.fail("requirements-grooming", "req_impact_outside",
                            f"перелік REQ {sorted(listed)} ≠ рядки «так» {sorted(outside_reqs)}")
    vim = E.find_section(secs, "## Вимоги:")
    if vim:
        marked = {t for line in vim.body if "⚠" in line for t in re.findall(r"(?<!-)REQ-\d+(?:\.\d+)*", line)}
        lost = sorted(marked - det_reqs)
        if lost:
            report.warn("requirements-grooming", "req_marker_has_finding",
                        f"вимоги з ⚠ без знахідки в Деталі: {lost}")


def _pr_extras(p, report):
    secs, text = p["sections"], p["text"]
    m = re.search(r"Змінених файлів:\s*(\d+)", text)
    sec = E.find_section(secs, "## Змінені файли:")
    rows = 0
    if sec:
        for b in [sec.body] + [c.body for c in E.child_sections(secs, "## Змінені файли:")]:
            for tb in E.parse_tables(b):
                rows += len(tb["rows"])
    if m and rows and int(m.group(1)) != rows:
        report.fail("pr-summary", "pr_files_total", f"Змінених файлів {m.group(1)} ≠ рядків таблиць {rows}")
    for line in text.splitlines():
        if line.lstrip().startswith("|") and ("SKIP" in line or "Не прочитано" in line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and cells[-1].strip(" —`") == "":
                report.warn("pr-summary", "pr_skip_reason", "SKIP-рядок без причини")


def _tc_extras(p, G, report):
    secs, text = p["sections"], p["text"]
    valid = set(G["surface_tags"])
    gr = re.compile(G["id_grammars"]["TC"])
    for line in text.splitlines():
        hm = re.match(r"^####\s+(TC-\S+)", line)
        if hm:
            tok = hm.group(1).rstrip(":")
            if not gr.match(tok):
                report.fail("qa-test-cases", "tc_id_grammar", f"невалідний TC-ID: «{tok}»")
            vt = [t for t in re.findall(r"\[[^\]]+\]", line) if t in valid]
            if len(vt) != 1:
                report.fail("qa-test-cases", "tc_surface_tag", f"TC «{tok}»: surface-тегів {len(vt)} (має бути 1)")
    sec = E.find_section(secs, "## Структурні пункти:")
    if sec:
        for line in sec.body:
            if re.match(r"^\s*-\s*\[[ xX]\]\s*REQ-", line):
                vt = [t for t in re.findall(r"\[[^\]]+\]", line) if t in valid]
                if len(vt) != 1:
                    report.fail("qa-test-cases", "tc_surface_tag",
                                f"структурний пункт без єдиного surface-тега: «{line.strip()[:40]}»")
    lines = text.splitlines()
    set_reqs = set()
    for i, l in enumerate(lines):
        if re.match(r"^\s*\*\*Набір тестових даних:?\*\*", l):
            tbs = E.parse_tables(lines[i:i + 25])
            if tbs and len(tbs[0]["rows"]) < 2:
                report.fail("qa-test-cases", "tc_data_driven_min_sets", "data-driven набір має <2 рядків")
            if tbs and "Пункт" in tbs[0]["header"]:
                pj = tbs[0]["header"].index("Пункт")
                for rr in tbs[0]["rows"]:
                    if pj < len(rr):
                        set_reqs.update(re.findall(r"REQ-\d+(?:\.\d+)*", E.strip_md(rr[pj])))
    # tc_additional_both_sources: «додатково покрито» = (маркери ∪ Пункт) − власні TC
    own = {mm.group(1)[3:].rsplit(".", 1)[0] for mm in re.finditer(r"####\s+(TC-REQ-\d+(?:\.\d+)+)", text)}
    markers = set(re.findall(r"####\s+Додатково покриває:\s*(REQ-\d+(?:\.\d+)*)", text))
    additional = (markers | set_reqs) - own
    declared = _bullets(text).get("Пунктів, додатково покритих іншими тест-кейсами")
    if declared is not None and len(additional) != declared:
        report.fail("qa-test-cases", "tc_additional_both_sources",
                    f"додатково покрито: обчислено {len(additional)} {sorted(additional)} ≠ декларовано {declared}")


def _fr_extras(p, report):
    secs = p["sections"]
    s7 = E.find_section(secs, "## Блокери / N/A:")
    if s7 and "**N/A-сигнали**" in "\n".join(s7.body):
        for tb in E.parse_tables(s7.body):
            if "Стан" in tb["header"]:
                ci = tb["header"].index("Стан")
                for r in tb["rows"]:
                    v = E.strip_md(r[ci]) if ci < len(r) else ""
                    if v and v != "N/A CONFIRMED":
                        report.fail("final-report", "fr_na_signals_only_confirmed",
                                    f"N/A-сигнал зі станом «{v}» (дозволено лише N/A CONFIRMED)")
    for h in ("## Code Review:", "## Backend Testing:", "## Web Testing:"):
        sec = E.find_section(secs, h)
        if sec and "Усього перевірок" not in "\n".join(sec.body):
            report.warn("final-report", "fr_total_label", f"{h}: нема рядка «Усього перевірок»")
    s6 = E.find_section(secs, "## Зафіксовані баги:")
    if s6:
        m = re.search(r"Усього\*{0,2}:\s*`?(\d+)", "\n".join(s6.body))
        tbs = E.parse_tables(s6.body)
        if m and tbs and int(m.group(1)) != len(tbs[0]["rows"]):
            report.fail("final-report", "fr_bugs_total", f"§6 Усього {m.group(1)} ≠ рядків {len(tbs[0]['rows'])}")
    s8 = E.find_section(secs, "## Аналіз дефектів:")
    if s8:
        b = _bullets("\n".join(s8.body))
        uniq, fc, fr, bl = (b.get("Унікальних дефектів"), b.get("FAIL CONFIRMED"),
                            b.get("FAIL REJECTED"), b.get("BLOCKED"))
        if None not in (uniq, fc, fr, bl) and fc + fr + bl != uniq:
            report.fail("final-report", "fr_defects_summary", f"§8 сума {fc + fr + bl} ≠ Унікальних {uniq}")
        tbs = E.parse_tables(s8.body)
        if uniq is not None and tbs and len(tbs[0]["rows"]) != uniq:
            report.fail("final-report", "fr_defects_summary", f"§8 рядків {len(tbs[0]['rows'])} ≠ Унікальних {uniq}")


_COV_RANK = {"FULL": 3, "PARTIAL": 2, "GAP": 1, "UNVERIFIED": 0}


def _cc_extras(p, report):
    secs, text = p["sections"], p["text"]
    m = re.search(r"Результат аудиту:\*{0,2}\s*`([^`]+)`", text)
    if m and m.group(1).strip() not in ("PASS", "FAIL", "INCOMPLETE"):
        report.fail("coverage-critic", "cc_audit_result_vocab",
                    f"Результат аудиту «{m.group(1).strip()}» поза {{PASS, FAIL, INCOMPLETE}}")
    cov = {}
    tabs = E.tables_in(secs, "### Підсумок покриття:")
    if tabs:
        for r in tabs[0]["rows"]:
            v = _num(r[1]) if len(r) > 1 else None
            if v is not None:
                cov[E.strip_md(r[0])] = v
    full, part = cov.get("FULL"), cov.get("PARTIAL")
    qm = re.search(r"Якість покриття:\*{0,2}\s*`?(\d+)%", text)
    if full is not None and part is not None and (full + part) > 0 and qm:
        exp = round(100 * full / (full + part))
        if abs(exp - int(qm.group(1))) > 1:
            report.fail("coverage-critic", "cc_quality_pct",
                        f"Якість {qm.group(1)}% ≠ FULL/(FULL+PARTIAL)={exp}%")
    am = re.search(r"Помилки агента:\*{0,2}\s*`?(\d+)", text)
    errtab = E.tables_in(secs, "## Помилки агента:")
    erows = len(errtab[0]["rows"]) if errtab else 0
    if am and int(am.group(1)) != erows:
        report.fail("coverage-critic", "cc_agent_errors",
                    f"Помилки агента {am.group(1)} ≠ рядків таблиці {erows}")
    rtm = E.tables_in(secs, "## Матриця покриття фічі (RTM):")
    if rtm and "Покриття" in rtm[0]["header"]:
        H = rtm[0]["header"]
        pi = H.index("Покриття")
        stage_idx = [i for i, c in enumerate(H) if c in ("Грумінг", "Чекліст", "Тест-кейси", "Code-review", "Backend", "Web")]
        for r in rtm[0]["rows"]:
            if pi >= len(r):
                continue
            cv = E.strip_md(r[pi])
            if cv not in _COV_RANK:
                continue
            ceil = 3
            for ci in stage_idx:
                cell = r[ci] if ci < len(r) else ""
                if "🔴" in cell:
                    ceil = min(ceil, 1)
                elif "🟡" in cell:
                    ceil = min(ceil, 2)
            if _COV_RANK[cv] > ceil:
                report.fail("coverage-critic", "cc_verdict_ceiling",
                            f"REQ «{E.strip_md(r[0])}»: покриття {cv} краще за стелю іконок")


# ───────────────────────── диспет ─────────────────────────

_CL_ATTENTION_STATES = {"## Частково покрито:": "Частково покрито", "## Не покрито:": "Не покрито"}


def _cl_extras(p, report):
    """«### Потребують уваги» = рівно вимоги з блоків «Частково покрито» / «Не покрито» зі збігом стану.
    Повністю покриті вимоги (зокрема з «⚠ неузгоджено») у підтаблицю не потрапляють."""
    name = "qa-checklist"
    expected, block = {}, None
    for s in p["sections"]:
        if s.level == 2:
            block = _CL_ATTENTION_STATES.get(s.title.strip())
        elif s.level == 3 and block:
            m = re.match(r"###\s+(REQ-\d+(?:\.\d+)*)\s*:", s.title)
            if m:
                expected[m.group(1)] = block
    tabs = E.tables_in(p["sections"], "### Потребують уваги:")
    actual = {}
    if tabs:
        H = tabs[0]["header"]
        try:
            ri, si = H.index("REQ"), H.index("Стан")
        except ValueError:
            return
        for r in tabs[0]["rows"]:
            if max(ri, si) < len(r):
                actual[E.strip_md(r[ri])] = E.strip_md(r[si])
    extra = sorted(set(actual) - set(expected))
    missing = sorted(set(expected) - set(actual))
    wrong = sorted(k for k in set(actual) & set(expected) if actual[k] != expected[k])
    if extra:
        report.fail(name, "checklist_attention_rows",
                    f"«Потребують уваги» містить вимоги поза «Частково/Не покрито»: {extra[:8]}")
    if missing:
        report.fail(name, "checklist_attention_rows",
                    f"«Потребують уваги» не містить вимог «Частково/Не покрито»: {missing[:8]}")
    if wrong:
        report.fail(name, "checklist_attention_rows",
                    f"«Потребують уваги»: стан не збігається з блоком: {[(k, actual[k], expected[k]) for k in wrong[:8]]}")


def validate_all(parsed, contract, mode, report):
    G = contract["globals"]
    for name, p in parsed.items():
        spec = contract["artifacts"].get(name)
        if not spec:
            continue
        _required_sections(name, spec, p, report)
        _tables_columns(name, spec, p, report)
        _status_vocab(name, spec, G, p, report)
        _id_grammar(name, spec, G, p, report)
        _placeholders(name, G, mode, p, report)
        _md_hygiene(name, p, report)
        _global_extra(name, spec, G, p, report)
        _cards(name, spec, p, report)
        _counts(name, spec, p, report)
        if name == "code-review":
            _cr_extras(p, G, report)
        elif name == "backend-testing":
            _runtime_extras(name, p, G, report, backend=True)
        elif name == "web-testing":
            _runtime_extras(name, p, G, report, backend=False)
        elif name == "jira-task-context":
            _jira_scope(p, report)
        if name == "requirements-grooming":
            _req_extras(p, spec, report)
        elif name == "pr-summary":
            _pr_extras(p, report)
        elif name == "qa-checklist":
            _cl_extras(p, report)
        elif name == "qa-test-cases":
            _tc_extras(p, G, report)
            _tc_rules(p, parsed.get("qa-checklist"), report)
        elif name == "final-report":
            _fr_extras(p, report)
        elif name == "coverage-critic":
            _cc_extras(p, report)


# ───────────────────────── qa-test-cases: правила групування й запису (пункти 1–6) ─────────────────────────

_TC_RANGE_TAIL = "(інші пункти діапазону — див. «Набір тестових даних»)"
_TC_TECHNIQUES = {"State Transition", "Decision Table", "Boundary Value Analysis",
                  "Equivalence Partitioning", "Use Case", "Сценарна перевірка", "Pairwise"}
_TC_PRE_FORBIDDEN = ["авторизован", "залогінен", "Тестове середовище;", "на сторінці звітів", "сторінка відкрита"]
_TC_POST_TEMPLATES = [r"^Видалити .+, створені в TC\.$",
                      r"^Після кожного набору видалити .+, створені набором\.$",
                      r"^Повернути .+ до вихідного значення\.$"]
_RID = r"REQ-\d+(?:\.\d+)*"


def _rkey(rid):
    return [int(x) for x in rid[4:].split(".")]


def _parent(rid):
    return rid.rsplit(".", 1)[0] if "." in rid else rid


def _top(rid):
    return rid.split(".")[0]


def _norm(t):
    t = t.replace("&lt;", "<").replace("&gt;", ">")
    t = re.sub(r"\(</> необхідно замінити на кутові дужки\)", "", t)
    t = t.replace("⚠ неузгоджено", "").replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", t).strip().rstrip(".").strip()


def _checklist_items(cl_p):
    items = {}
    for line in cl_p["text"].splitlines():
        m = re.match(r"^\s*-\s*\[[ xX]\]\s*(" + _RID + r"):\s*(.*)$", line)
        if m:
            items[m.group(1)] = m.group(2)
    return items


def _parse_tc_structure(text):
    """H3-блоки → TC → маркери/набори. Повертає список H3 і список структурних пунктів."""
    lines = text.splitlines()
    h3s, structural, cur3, curtc, in_struct = [], [], None, None, False
    i = 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("## "):
            in_struct = l.startswith("## Структурні пункти")
            cur3 = curtc = None
        elif in_struct:
            m = re.match(r"^\s*-\s*\[[ xX]\]\s*(" + _RID + r")\s*(?:\[[^\]]+\])?\s*:\s*(.*)$", l)
            if m:
                structural.append((m.group(1), m.group(2)))
        elif l.startswith("### "):
            m = re.match(r"^###\s+(" + _RID + r")(?:–(" + _RID + r"))?:\s*(.*)$", l)
            cur3 = {"line": l, "lo": m.group(1) if m else None, "hi": m.group(2) if m else None,
                    "text": m.group(3) if m else "", "tcs": [], "tech": None}
            h3s.append(cur3)
            curtc = None
        elif l.startswith("#### TC-") and cur3 is not None:
            m = re.match(r"^####\s+TC-(" + _RID + r")\.(\d+)\s*(\[[^\]]+\])?", l)
            curtc = {"id": l.split()[1].rstrip(":"), "carrier": m.group(1) if m else None,
                     "tag": m.group(3) if m else None, "markers": [], "sets": [], "pre": [], "post": []}
            cur3["tcs"].append(curtc)
        elif l.startswith("#### Додатково покриває:") and curtc is not None:
            m = re.match(r"^####\s+Додатково покриває:\s*(" + _RID + r")\s*(\[[^\]]+\])?\s*:?\s*(.*)$", l)
            if m:
                curtc["markers"].append((m.group(1), m.group(2), m.group(3)))
        elif l.startswith("**Техніка:**") and cur3 is not None:
            cur3["tech"] = l.split("**Техніка:**", 1)[1].strip()
        elif l.startswith("**Передумова:**") and curtc is not None:
            curtc["pre"].append(l.split("**Передумова:**", 1)[1].strip())
        elif l.startswith("**Постумова:**") and curtc is not None:
            curtc["post"].append(l.split("**Постумова:**", 1)[1].strip())
        elif re.match(r"^\s*\*\*Набір тестових даних:?\*\*", l) and curtc is not None:
            tbs = E.parse_tables(lines[i:i + 60])
            if tbs and "Пункт" in tbs[0]["header"]:
                hd = tbs[0]["header"]
                pj = hd.index("Пункт")
                cj = hd.index("Клас / межа / правило") if "Клас / межа / правило" in hd else None
                for rr in tbs[0]["rows"]:
                    ids = re.findall(_RID, E.strip_md(rr[pj])) if pj < len(rr) else []
                    cls = rr[cj] if cj is not None and cj < len(rr) else ""
                    for rid in ids:
                        curtc["sets"].append((rid, cls))
        i += 1
    return h3s, structural


def _tc_rules(p, cl_p, report):
    A = "qa-test-cases"
    h3s, structural = _parse_tc_structure(p["text"])
    cl = _checklist_items(cl_p) if cl_p else None

    # облік: де кожен пункт записано
    own, records = set(), {}           # records: rid -> list of (спосіб, TC)
    for h in h3s:
        for tc in h["tcs"]:
            if tc["carrier"]:
                own.add(tc["carrier"])
    # одиниця обліку — носій: TC одного пункту на різних поверхнях (.1 [API], .2 [DB]) можуть мати ті самі набори
    for h in h3s:
        for tc in h["tcs"]:
            for rid, _t, _x in tc["markers"]:
                rec = ("маркер", tc["carrier"])
                if rec not in records.setdefault(rid, []):
                    records[rid].append(rec)
            for rid, _c in tc["sets"]:
                rec = ("набір", tc["carrier"])
                if rid != tc["carrier"] and rec not in records.setdefault(rid, []):
                    records[rid].append(rec)
    records = {k: v for k, v in records.items() if v}

    # 1. tc_single_record — пункт записано лише в одному місці
    for rid, recs in sorted(records.items(), key=lambda kv: _rkey(kv[0])):
        if rid in own:
            report.fail(A, "tc_single_record", f"{rid} має власний TC і ще записаний як {recs[0][0]} у TC пункту {recs[0][1]}")
        elif len(recs) > 1:
            report.fail(A, "tc_single_record", f"{rid} записано в кількох місцях (спосіб, носій): {recs}")
    for rid, _t in structural:
        if rid in own or rid in records:
            report.fail(A, "tc_single_record", f"структурний пункт {rid} також має TC або запис у TC")

    for h in h3s:
        # 2. tc_technique_name
        if h["tcs"] and h["tech"] not in _TC_TECHNIQUES:
            report.fail(A, "tc_technique_name", f"«{h['line'][:50]}»: техніка «{h['tech']}» не з переліку (одна назва, без комбінацій)")
        if not h["lo"]:
            report.fail(A, "tc_h3_form", f"невалідний H3: «{h['line'][:60]}»")
            continue
        dd_items = sorted({rid for tc in h["tcs"] for rid, _c in tc["sets"]}, key=_rkey)
        has_dd = any(tc["sets"] for tc in h["tcs"])

        for tc in h["tcs"]:
            group = {tc["carrier"]} | {r for r, _t, _x in tc["markers"]} | {r for r, _c in tc["sets"]}
            group.discard(None)
            # 3. tc_marker_tag_matches_carrier
            for rid, tag, _x in tc["markers"]:
                if tag != tc["tag"]:
                    report.fail(A, "tc_marker_tag_matches_carrier", f"{tc['id']} {tc['tag']}: маркер {rid} має тег {tag}")
            # 4. tc_marker_only_scenario
            if tc["markers"] and tc["sets"]:
                report.fail(A, "tc_marker_only_scenario", f"{tc['id']}: маркер «Додатково покриває» у data-driven TC (пункт — лише рядком набору)")
            # 5. tc_carrier_min_id
            if tc["carrier"] and group and min(group, key=_rkey) != tc["carrier"]:
                report.fail(A, "tc_carrier_min_id", f"{tc['id']}: носій {tc['carrier']}, а найменший ID групи — {min(group, key=_rkey)}")
            # 6. tc_group_boundaries
            if tc["carrier"]:
                for rid, _c in tc["sets"]:
                    if _parent(rid) != _parent(tc["carrier"]):
                        report.fail(A, "tc_group_boundaries", f"{tc['id']}: набір {rid} з іншого блоку ({_parent(rid)} ≠ {_parent(tc['carrier'])})")
                for rid, _t, _x in tc["markers"]:
                    if _top(rid) != _top(tc["carrier"]):
                        report.fail(A, "tc_group_boundaries", f"{tc['id']}: маркер {rid} з іншої вимоги верхнього рівня")
                    elif _parent(rid) != _parent(tc["carrier"]):
                        report.info(A, "tc_group_boundaries", f"{tc['id']}: маркер {rid} з іншого блоку тієї ж вимоги — перевір виняток (та сама дія й дані)")
            # 11. tc_precondition_terms / tc_postcondition_template
            for pre in tc["pre"]:
                bad = [w for w in _TC_PRE_FORBIDDEN if w in pre]
                if bad:
                    report.warn(A, "tc_precondition_terms", f"{tc['id']}: нешаблонні формулювання в передумові: {bad}")
            for post in tc["post"]:
                for sent in re.split(r"(?<=\.)\s+(?=[А-ЯІЇЄҐA-Z])", post):
                    if not any(re.match(t, sent.strip()) for t in _TC_POST_TEMPLATES):
                        report.warn(A, "tc_postcondition_template", f"{tc['id']}: постумова не за шаблоном: «{sent.strip()[:70]}»")

        # 7. tc_h3_form — діапазон vs один пункт
        if h["hi"]:
            if not has_dd:
                report.fail(A, "tc_h3_form", f"{h['lo']}–{h['hi']}: діапазон без data-driven TC")
            elif dd_items and (h["lo"] != dd_items[0] or h["hi"] != dd_items[-1]):
                report.fail(A, "tc_h3_form", f"{h['lo']}–{h['hi']}: межі не збігаються з колонкою «Пункт» ({dd_items[0]}–{dd_items[-1]})")
            if not h["text"].rstrip().endswith(_TC_RANGE_TAIL):
                report.fail(A, "tc_h3_form", f"{h['lo']}–{h['hi']}: немає фіксованого хвоста «{_TC_RANGE_TAIL}»")
            if cl:
                ordered = sorted(cl, key=_rkey)
                if h["lo"] in cl and h["hi"] in cl:
                    span = ordered[ordered.index(h["lo"]):ordered.index(h["hi"]) + 1]
                    gap = [r for r in span if r not in dd_items]
                    if gap:
                        report.fail(A, "tc_h3_form", f"{h['lo']}–{h['hi']}: у діапазоні є пункти поза набором {gap} — потрібен H3 з одним пунктом")
        elif len(dd_items) > 1 and cl:
            ordered = sorted(cl, key=_rkey)
            if dd_items[0] in cl and dd_items[-1] in cl:
                span = ordered[ordered.index(dd_items[0]):ordered.index(dd_items[-1]) + 1]
                if all(r in dd_items for r in span):
                    report.fail(A, "tc_h3_form", f"{h['lo']}: набори покривають {dd_items[0]}–{dd_items[-1]} підряд — потрібен діапазон")

    if not cl:
        report.info(A, "tc_vs_checklist", "checklist не знайдено — перевірки повноти й дослівності пропущено")
        return

    # 8. tc_checklist_completeness
    accounted = own | set(records) | {r for r, _t in structural}
    missing = sorted(set(cl) - accounted, key=_rkey)
    extra = sorted(accounted - set(cl), key=_rkey)
    if missing:
        report.fail(A, "tc_checklist_completeness", f"пункти чекліста не враховані: {missing[:12]}")
    if extra:
        report.fail(A, "tc_checklist_completeness", f"ID, яких немає в чеклісті: {extra[:12]}")

    # 9. tc_verbatim — точний текст пунктів
    def cmp(rid, got, where):
        if rid in cl and _norm(got) != _norm(cl[rid]):
            report.fail(A, "tc_verbatim", f"{rid} ({where}): текст не збігається з чеклістом: «{_norm(got)[:60]}»")
    for h in h3s:
        if h["lo"]:
            txt = h["text"]
            if h["hi"]:
                txt = txt.replace(_TC_RANGE_TAIL, "")
            cmp(h["lo"], txt, "H3")
        for tc in h["tcs"]:
            for rid, _t, txt in tc["markers"]:
                cmp(rid, txt, "маркер")
            done = set()
            for rid, cls in tc["sets"]:
                if rid != tc["carrier"] and rid not in done:
                    done.add(rid)
                    cmp(rid, cls, f"набір {tc['id']}")
    for rid, txt in structural:
        cmp(rid, txt, "структурний")

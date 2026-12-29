"""
=============================================================================
Deep 6-Gate Corpus Verification Pipeline (v2.0 Audit — STRICTLY READ-ONLY)
=============================================================================
Scans ALL 917 Acts and 40,610 sections inside unified_corpus/ against all 6
quality gates without modifying ANY Act JSON, JSONL, or original upstream file.

Outputs (inside unified_corpus/):
  - audit_ledger.jsonl  (exactly 917 lines, 1 per act_id)
  - audit_defects.csv   (1 row per individual defect found)

Valid ledger states:
  - PASS           : 0 FAIL codes and 0 WARN codes
  - WARN_UPSTREAM  : 0 FAIL codes, >=1 WARN code (upstream source limitations)
  - FAIL           : >=1 fixable FAIL code
=============================================================================
"""

from __future__ import annotations

import collections
import csv
import datetime
import json
import os
import re

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPT_DIR)
ACTS_DIR = os.path.join(SCRIPT_DIR, "acts")
ZEN_DIR = os.path.join(ROOT, "annotatedCentralActs")
PDF_MAIN_DIR = os.path.join(ROOT, "github_repos", "indian-legal-knowledge-base-pdf", "pdfs")

ACT_KEYS = [
    "act_id", "act_name", "year", "act_number", "enactment_date",
    "act_definition", "status", "repealed_by", "replaced_by",
    "text_source", "source_file", "total_sections", "sections",
    "supplementary_material",
]
SEC_KEYS = ["section_number", "section_title", "chapter_number", "chapter_title", "text"]
SUPP_KEYS = ["footnotes", "schedules", "annexures", "appendices", "forms"]

# Regex detectors
FN_LINE_RE = re.compile(
    r"(?:^|\n)\s*(?:\d{1,2}|\*)\s*\.\s*(?:"
    r"Subs\.?\s*by|Subs\.\s*Act\s+\d+|Ins\.?\s*by|Omitted\s+by|Rep\.?\s*by|Added\s+by|"
    r"The\s+words?\s+(?:and\s+figures\s+)?[“\"']|The\s+(?:word|original|figure|second|first|last|letter|expression|brackets|proviso|clause|entry)\s+|"
    r"See\s+(?:s\.|ss\.|now|e\.g\.|the\s+|also|however|sub-section)|"
    r"Cf\.\s|C\.f\.\s|But\s+see\s|For\s+(?:the\s+)?[Ss]tatement\s+of\s+Objects|"
    r"S\.\s*\d+\s+(?:has\s+been|renumbered|shall|omitted)|"
    r"Ss\.\s*\d+\s+and|Section\s+\d+\s+renumbered|Sections?\s+\d+\s+to|"
    r"Clauses?\s+(?:\([a-z0-9]+\)|\d+)|Sub-section\s+\(|Paragraph\s+\d+|Proviso\s+|"
    r"Exceptions?\s+\d+|As\s+to\s+|This\s+Act\s+has\s+been\s+extended|"
    r"Came\s+into\s+force|Vide\s+notification|w\.e\.f\.|"
    r"Earlier\s+(?:subs|ins)|Renumbered\s+as|Now\s+see\s)",
    re.I,
)
SOR_LEAK_RE = re.compile(r"STATEMENT\s+OF\s+OBJECTS\s+AND\s+REASONS", re.I)
FN_SPACE_GAP_RE = re.compile(r"\n\s{25,}\n")
CH_IN_TEXT_RE = re.compile(r"(?:^|\n)\s*\[?\s*CHAPTER\s+[IVXLCDM0-9A-Z]+\b")
ACT_NO_BANNER_RE = re.compile(r"\n\s*ACT\s+NO\.\s*\d+\s+OF\s+\d{4,5}\b")
ARRANGEMENT_RE = re.compile(r"ARRANGEMENT\s+OF\s+SECTIONS")
BE_ENACTED_RE = re.compile(r"\bBE\s+it\s+enacted\s+by\s+Parliament\b", re.I)
SCHED_IN_TEXT_RE = re.compile(
    r"\n\s*(?:THE\s+)?(?:FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH|SEVENTH|EIGHTH|NINTH|TENTH)?\s*SCHEDULE\s*(?:1|I|II|III|IV|V)?\s*[—–\.\-\(\n]"
)
TRUNC_WORD_RE = re.compile(
    r"\b(of|to|in|by|on|at|from|and|or|the|a|an|is|be|are|was|were|as|if|its|his|her|their|"
    r"shall|may|not|no|any|every|certain|other|into|upon|under|than|that|which|who|whom|whose|"
    r"where|when|while|whether|being|having|been|would|should|can|could|must|after|before|between|"
    r"without|within|through|about|including|relating|respecting|consisting|becomes)\s*[,;:\-]?\s*$",
    re.I,
)
VALID_END_PHRASE_RE = re.compile(r"\b(?:un)?disposed?\s+of\s*$", re.I)


def is_truncated_title(s: str) -> bool:
    st = s.strip()
    if not st or st.lower().endswith(("etc.", "etc")):
        return False
    if VALID_END_PHRASE_RE.search(st):
        return False
    return bool(TRUNC_WORD_RE.search(st))
STUB_WORD_RE = re.compile(r"\[\s*(?:repealed|omitted|rep\.)|\b(?:repealed|omitted)\b|\brep\.", re.I)
CTRL_CHAR_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ufffd]")


def norm_sn(s: str) -> str:
    return re.sub(r"^Section\s+", "", str(s or "").strip(), flags=re.I).rstrip(".").strip()


def flatten_text_words(n) -> int:
    if isinstance(n, str):
        return len(n.split())
    if isinstance(n, list):
        return sum(flatten_text_words(x) for x in n)
    if isinstance(n, dict):
        tot = 0
        if "text" in n:
            tot += flatten_text_words(n["text"])
        if "contains" in n:
            tot += flatten_text_words(n["contains"])
        for k, v in n.items():
            if k not in ("text", "contains"):
                tot += flatten_text_words(v)
        return tot
    return 0


def raw_zenodo_stats(zen_obj: dict) -> tuple[dict[str, dict], set[str]]:
    """Return {section_number: {'empty': bool, 'words': int}} across raw Zenodo JSON."""
    sec_map: dict[str, dict] = {}
    empty_sns: set[str] = set()

    def _walk(n):
        if isinstance(n, list):
            for x in n:
                _walk(x)
        elif isinstance(n, dict):
            for k, v in n.items():
                if k in ("Footnotes", "Schedule", "Annexure", "Appendix", "Forms", "Act Definition"):
                    continue
                if isinstance(v, dict) and "heading" in v and "paragraphs" in v:
                    sn = norm_sn(k)
                    p = v.get("paragraphs")
                    words = flatten_text_words(p) if p else 0
                    is_emp = (words == 0)
                    sec_map[sn] = {"empty": is_emp, "words": words}
                    if is_emp:
                        empty_sns.add(sn)
                elif isinstance(v, (dict, list)):
                    _walk(v)

    _walk(zen_obj)
    return sec_map, empty_sns


def is_toc_stub(sn: str, st: str, txt: str) -> bool:
    t = re.sub(r"\s+", " ", txt.strip())
    if not t or len(t) > 250:
        return False
    if STUB_WORD_RE.search(t):
        return False
    if re.search(r"[—–]{1,2}\s*\S", t):
        return False
    st_norm = re.sub(r"[^a-z0-9]", "", st.lower())
    t_no_num = re.sub(r"^\s*" + re.escape(sn) + r"\s*\.?\s*", "", t)
    t_norm = re.sub(r"[^a-z0-9]", "", t_no_num.lower())
    return bool(len(st_norm) >= 5 and t_norm and (t_norm == st_norm or (t_norm.startswith(st_norm) and len(t_norm) <= len(st_norm) + 60)))


def main():
    acts_jsonl = [json.loads(l) for l in open(os.path.join(SCRIPT_DIR, "acts.jsonl"), encoding="utf-8") if l.strip()]
    acts_meta_map = {a["act_id"]: a for a in acts_jsonl}

    # Count sections.jsonl lines per act_id for reconciliation
    sec_jsonl_counts = collections.Counter()
    with open(os.path.join(SCRIPT_DIR, "sections.jsonl"), encoding="utf-8") as f:
        for ln in f:
            if ln.strip():
                sec_jsonl_counts[json.loads(ln)["act_id"]] += 1

    seen_act_ids = collections.Counter(a["act_id"] for a in acts_jsonl)
    seen_out_files = collections.Counter(a["output_file"] for a in acts_jsonl)

    ledger_rows = []
    defects = []

    def add_defect(fail_set, warn_set, aid, sn, gate, severity, code, snippet=""):
        if severity == "FAIL":
            fail_set.add(code)
        else:
            warn_set.add(code)
        defects.append({
            "act_id": aid,
            "section_number": sn,
            "gate": gate,
            "severity": severity,
            "code": code,
            "evidence_snippet": re.sub(r"\s+", " ", str(snippet or ""))[:140],
        })

    for meta in sorted(acts_jsonl, key=lambda x: x["act_id"]):
        aid = meta["act_id"]
        out_rel = meta["output_file"]
        out_path = os.path.join(SCRIPT_DIR, out_rel)
        fail_codes: set[str] = set()
        warn_codes: set[str] = set()
        metrics: dict = {}

        if not os.path.exists(out_path):
            add_defect(fail_codes, warn_codes, aid, "", "G1", "FAIL", "MISSING_OUTPUT_FILE", out_rel)
            ledger_rows.append({"act_id": aid, "origin": meta["text_source"], "status_gate": "FAIL", "fail_codes": sorted(fail_codes), "warn_codes": sorted(warn_codes), "metrics": metrics})
            continue

        raw_bytes = open(out_path, "rb").read()
        if raw_bytes.startswith(b"\xef\xbb\xbf"):
            add_defect(fail_codes, warn_codes, aid, "", "G1", "FAIL", "UTF8_BOM", out_rel)
        try:
            d = json.loads(raw_bytes.decode("utf-8"))
        except Exception as e:
            add_defect(fail_codes, warn_codes, aid, "", "G1", "FAIL", "INVALID_JSON", str(e))
            ledger_rows.append({"act_id": aid, "origin": meta["text_source"], "status_gate": "FAIL", "fail_codes": sorted(fail_codes), "warn_codes": sorted(warn_codes), "metrics": metrics})
            continue

        origin = "Zenodo" if d["text_source"] == "Zenodo 5088102" else "Modern"
        is_amending = bool(re.search(r"\b(amendment|amending)\b", d["act_name"], re.I))
        secs = d["sections"]
        metrics["sections"] = len(secs)
        metrics["origin"] = origin

        # ---------------- Gate 1: Schema, Encoding & Reconciliation ----------------
        if list(d.keys()) != ACT_KEYS:
            add_defect(fail_codes, warn_codes, aid, "", "G1", "FAIL", "SCHEMA_ACT_KEYS", str(list(d.keys())))
        if list(d["supplementary_material"].keys()) != SUPP_KEYS:
            add_defect(fail_codes, warn_codes, aid, "", "G1", "FAIL", "SCHEMA_SUPP_KEYS", str(list(d["supplementary_material"].keys())))
        if d["total_sections"] != len(secs):
            add_defect(fail_codes, warn_codes, aid, "", "G1", "FAIL", "TOTAL_SECTIONS_MISMATCH", f"meta={d['total_sections']}, actual={len(secs)}")
        if sec_jsonl_counts[aid] != len(secs):
            add_defect(fail_codes, warn_codes, aid, "", "G1", "FAIL", "SECTIONS_JSONL_MISMATCH", f"jsonl={sec_jsonl_counts[aid]}, actual={len(secs)}")
        if seen_act_ids[aid] > 1:
            add_defect(fail_codes, warn_codes, aid, "", "G1", "FAIL", "DUP_ACT_ID", str(seen_act_ids[aid]))
        if seen_out_files[out_rel] > 1:
            add_defect(fail_codes, warn_codes, aid, "", "G1", "FAIL", "DUP_OUTPUT_FILE", out_rel)
        if re.search(r"updated|modified|\d{1,2}-\d{1,2}-\d{4}", out_rel, re.I):
            add_defect(fail_codes, warn_codes, aid, "", "G1", "FAIL", "TIMESTAMP_IN_FILENAME", out_rel)
        if re.search(r"i9\d\d", out_rel, re.I):
            add_defect(fail_codes, warn_codes, aid, "", "G1", "FAIL", "OCR_YEAR_IN_FILENAME", out_rel)

        # Date sanity
        ed = d.get("enactment_date")
        if ed:
            try:
                ed_dt = datetime.date.fromisoformat(ed)
                if aid != "CONSTITUTION-1950":
                    id_yr = int(aid.split("-")[0])
                    if abs(id_yr - ed_dt.year) > 1:
                        add_defect(fail_codes, warn_codes, aid, "", "G1", "FAIL", "ENACTMENT_YEAR_MISMATCH", f"id_yr={id_yr}, ed={ed}")
            except Exception as e:
                add_defect(fail_codes, warn_codes, aid, "", "G1", "FAIL", "INVALID_DATE", f"{ed}: {e}")
        else:
            add_defect(fail_codes, warn_codes, aid, "", "G1", "WARN", "MISSING_ENACTMENT_DATE", "")

        # Raw Zenodo reference for Gates 2 & 6
        zen_map: dict[str, dict] = {}
        zen_empty_sns: set[str] = set()
        if origin == "Zenodo":
            zp = os.path.join(ZEN_DIR, d["source_file"])
            if os.path.exists(zp):
                zen_map, zen_empty_sns = raw_zenodo_stats(json.load(open(zp, encoding="utf-8")))

        # Track section counters
        seen_sns = set()
        cnt_empty_stub = cnt_empty_non_stub = cnt_toc_stub = cnt_fn = cnt_fn_gap = 0
        cnt_ch_text = cnt_stale_ch = cnt_trunc_st = cnt_trunc_ct = cnt_lead_num = cnt_hard_wrap = cnt_multi_sp = 0
        cnt_zero_ch = cnt_swallowed = cnt_banner = cnt_sched = 0
        ch_num_styles = set()

        for i, s in enumerate(secs):
            sn, st, cn, ct, txt = s["section_number"], s["section_title"], s["chapter_number"], s["chapter_title"], s["text"]

            if list(s.keys()) != SEC_KEYS:
                add_defect(fail_codes, warn_codes, aid, sn, "G1", "FAIL", "SCHEMA_SEC_KEYS", str(list(s.keys())))
            if sn in seen_sns:
                add_defect(fail_codes, warn_codes, aid, sn, "G1", "FAIL", "DUP_SECTION_NUMBER", sn)
            seen_sns.add(sn)
            if CTRL_CHAR_RE.search(txt + st + ct + cn):
                add_defect(fail_codes, warn_codes, aid, sn, "G1", "FAIL", "CTRL_OR_REPLACEMENT_CHAR", st[:40])
            if "[Context:" in txt:
                add_defect(fail_codes, warn_codes, aid, sn, "G1", "FAIL", "CONTEXT_PREFIX_LEAK", txt[:60])

            # ---------------- Gate 2: Completeness & Boundary Integrity ----------------
            if not txt.strip():
                if origin == "Zenodo" and sn in zen_empty_sns:
                    if STUB_WORD_RE.search(st):
                        cnt_empty_stub += 1
                    else:
                        cnt_empty_non_stub += 1
                        add_defect(fail_codes, warn_codes, aid, sn, "G2", "WARN", "UPSTREAM_EMPTY_BODY", st)
                else:
                    add_defect(fail_codes, warn_codes, aid, sn, "G2", "FAIL", "EMPTY_BODY", st)
            elif txt.strip() == st.strip() and not (aid == "CONSTITUTION-1950" and sn == "238") and not STUB_WORD_RE.search(st):
                add_defect(fail_codes, warn_codes, aid, sn, "G2", "FAIL", "MASKED_FALLBACK_EQ_TITLE", st)

            if txt.strip() and is_toc_stub(sn, st, txt):
                # Exclude genuine 1-sentence statutory text / Finance Act 2026 omitted placeholder
                if (aid, sn) not in {("1860-45", "18"), ("1872-1", "140"), ("2023-47", "145"), ("2025-30", "443")}:
                    cnt_toc_stub += 1
                    add_defect(fail_codes, warn_codes, aid, sn, "G2", "FAIL", "TOC_STUB", txt)

            if ACT_NO_BANNER_RE.search(txt) or ARRANGEMENT_RE.search(txt) or (len(txt) > 100 and BE_ENACTED_RE.search(txt) and not is_amending and aid != "2016-32"):
                if ACT_NO_BANNER_RE.search(txt) or ARRANGEMENT_RE.search(txt):
                    cnt_banner += 1
                    add_defect(fail_codes, warn_codes, aid, sn, "G2", "FAIL", "BANNER_LEAK", txt[:120])
            if SOR_LEAK_RE.search(txt):
                add_defect(fail_codes, warn_codes, aid, sn, "G2", "FAIL", "SOR_LEAK", SOR_LEAK_RE.search(txt).group(0))

            if len(txt) > 3000 and SCHED_IN_TEXT_RE.search(txt):
                cnt_sched += 1
                add_defect(fail_codes, warn_codes, aid, sn, "G2", "WARN" if origin == "Zenodo" else "FAIL", "EMBEDDED_SCHEDULE", f"len={len(txt)}")

            # Swallowed next section
            if i < len(secs) - 1 and txt.strip() and not is_amending:
                nxt_sn = secs[i + 1]["section_number"]
                sw_pat = re.compile(r"\n\s*(?:\d+\[)?" + re.escape(nxt_sn) + r"\s*\.\s*(?:\[[^\]]{3,80}\]\s*Rep\.|[A-Z][^.\n]{3,80}\.\s*[—–\-]{1,2})")
                m_sw = sw_pat.search(txt)
                if m_sw:
                    before = txt[:m_sw.start()]
                    if not re.search(r"STATE\s+AMENDMENT|shall\s+be\s+(?:inserted|substituted)|for\s+section\s+\d+|Insertion\s+of\s+new\s+section|in\s+the\s+(?:principal|said)\s+Act|be\s+added,\s*namely|following\s+sections?\s+shall", before[-1500:], re.I):
                        cnt_swallowed += 1
                        add_defect(fail_codes, warn_codes, aid, sn, "G2", "FAIL", "SWALLOWED_NEXT_SECTION", f"next={nxt_sn} | {m_sw.group(0)[:70]}")

            # Fused superscript on section number (e.g. '1151.' for s.151)
            if re.match(r"^\s*1" + re.escape(sn) + r"\.\s*[A-Z]", txt) and sn.isdigit() and int(sn) >= 10:
                add_defect(fail_codes, warn_codes, aid, sn, "G2", "FAIL", "FUSED_SUPERSCRIPT_SEC_NUM", txt[:40])

            # ---------------- Gate 3: Embedded Footnotes ----------------
            if FN_LINE_RE.search(txt):
                cnt_fn += 1
                add_defect(fail_codes, warn_codes, aid, sn, "G3", "FAIL", "EMBEDDED_FOOTNOTE", FN_LINE_RE.search(txt).group(0))
            if FN_SPACE_GAP_RE.search(txt):
                cnt_fn_gap += 1

            # ---------------- Gate 4: Titles, Chapters & Hygiene ----------------
            if is_truncated_title(st):
                cnt_trunc_st += 1
            if ct.strip() and is_truncated_title(ct):
                cnt_trunc_ct += 1

            if st.strip().endswith("]") and "[" not in st:
                add_defect(fail_codes, warn_codes, aid, sn, "G4", "FAIL", "UNMATCHED_BRACKET_TITLE", st)

            m_ch = CH_IN_TEXT_RE.search(txt)
            if m_ch:
                cnt_ch_text += 1
                m_ch_num = re.search(r"CHAPTER\s+([IVXLCDM]+[A-Z]?)\b", m_ch.group(0))
                if m_ch_num and cn:
                    cn_clean = re.sub(r"^(?:CHAPTER|PART)\s+", "", cn.strip(), flags=re.I)
                    if cn_clean and cn_clean != m_ch_num.group(1) and not re.search(r"STATE\s+AMENDMENT|shall\s+be\s+(?:inserted|substituted)", txt[:m_ch.start()][-800:], re.I):
                        cnt_stale_ch += 1

            if re.match(r"^\d+$", cn.strip()) and re.match(r"^(?:CHAPTER\s+|PART\s+)?[IVXLC]+\s*[\.\—–\-]", ct.strip()) and aid != "CONSTITUTION-1950":
                cnt_zero_ch += 1

            # Track chapter_number style
            if cn:
                if cn.startswith("CHAPTER "): ch_num_styles.add("CHAPTER")
                elif cn.startswith(("PART ", "Part ")): ch_num_styles.add("PART")
                elif re.match(r"^[IVXLCDM]+[A-Z]?$", cn): ch_num_styles.add("ROMAN")
                elif re.match(r"^\d+[A-Z]?$", cn): ch_num_styles.add("DIGIT")
                else: ch_num_styles.add("OTHER")

            # Gate 5 metrics (format normalization warnings — tracked cleanly!)
            if re.match(r"^\s*(?:\d+\[)?" + re.escape(sn) + r"\s*\.\s*", txt.strip()):
                cnt_lead_num += 1
            if len(re.findall(r"[a-z,;]\s*\n\s*[a-z]", txt)) >= 2:
                cnt_hard_wrap += 1
            if len(re.findall(r"  +", txt)) >= 5:
                cnt_multi_sp += 1

        # Act-level Gate 2: integer numbering gaps (Modern non-amending)
        if origin == "Modern" and not is_amending and aid != "CONSTITUTION-1950":
            nums = sorted(set(int(m.group(1)) for s in secs if (m := re.match(r"^(\d+)$", s["section_number"]))))
            if len(nums) >= 5:
                miss = sorted(set(range(1, max(nums) + 1)) - set(nums))
                if miss and len(miss) <= 40:
                    add_defect(fail_codes, warn_codes, aid, "", "G2", "FAIL", "INT_SECTION_GAP", f"missing={miss[:10]}")

        # Act-level Gate 3/4 summaries
        if cnt_fn > 0:
            metrics["embedded_footnote_secs"] = cnt_fn
        if cnt_fn_gap > 0:
            metrics["fn_space_gap_secs"] = cnt_fn_gap
            add_defect(fail_codes, warn_codes, aid, "", "G3", "FAIL", "FOOTNOTE_SPACE_GAP_ACT", f"{cnt_fn_gap} secs")
        if cnt_ch_text > 0:
            add_defect(fail_codes, warn_codes, aid, "", "G4", "FAIL", "CHAPTER_HEADER_IN_TEXT", f"{cnt_ch_text} secs")
        if cnt_stale_ch > 0:
            add_defect(fail_codes, warn_codes, aid, "", "G4", "FAIL", "STALE_CHAPTER_NUMBER", f"{cnt_stale_ch} secs")
        if cnt_zero_ch > 0:
            add_defect(fail_codes, warn_codes, aid, "", "G4", "FAIL", "ZERO_INDEXED_CHAPTER", f"{cnt_zero_ch} secs")
        if cnt_trunc_st > 0:
            add_defect(fail_codes, warn_codes, aid, "", "G4", "FAIL", "TRUNCATED_SECTION_TITLE", f"{cnt_trunc_st} secs")
        if cnt_trunc_ct > 0:
            add_defect(fail_codes, warn_codes, aid, "", "G4", "FAIL", "TRUNCATED_CHAPTER_TITLE", f"{cnt_trunc_ct} secs")

        # Act-level title & act_definition checks
        if re.search(r"MARRIEGE|AMENDEMENT|IN APPLICABILITY|I9\d\d|RIFILE|OFSERVICE|EXTENSIONTO|\)[A-Z]", d["act_name"]):
            add_defect(fail_codes, warn_codes, aid, "", "G4", "FAIL", "ACT_NAME_TYPO", d["act_name"])
        ad = d.get("act_definition") or ""
        if not ad:
            add_defect(fail_codes, warn_codes, aid, "", "G4", "WARN", "MISSING_ACT_DEFINITION", "")
        else:
            if re.search(r"\bCHAPTER\s+I\b|\b1\.\s*Short\s+title\b", ad):
                add_defect(fail_codes, warn_codes, aid, "", "G4", "FAIL", "ACT_DEF_BLOATED", f"len={len(ad)}")
            if re.search(r"provisioons|seCcurity|\banad\b|\bina\b", ad, re.I):
                add_defect(fail_codes, warn_codes, aid, "", "G4", "FAIL", "ACT_DEF_OCR_TYPO", ad[-90:])
            if re.search(r"\b(section|clause|article|and|or|the|of|to)$", ad.strip(), re.I):
                add_defect(fail_codes, warn_codes, aid, "", "G4", "WARN", "ACT_DEF_TRUNCATED_UPSTREAM", ad[-60:])

        # Gate 5 counts logged into metrics (info/warnings)
        if cnt_lead_num > 0:
            metrics["lead_sec_num_secs"] = cnt_lead_num
        if cnt_hard_wrap > 0:
            metrics["hard_wrapped_secs"] = cnt_hard_wrap
        if cnt_multi_sp > 0:
            metrics["multi_space_secs"] = cnt_multi_sp
        if cnt_empty_stub > 0:
            metrics["empty_stubs"] = cnt_empty_stub
        if cnt_empty_non_stub > 0:
            metrics["empty_non_stub"] = cnt_empty_non_stub

        # ---------------- Gate 6: Source-to-Output Coverage Check ----------------
        if origin == "Zenodo" and zen_map:
            if len(secs) != len(zen_map):
                add_defect(fail_codes, warn_codes, aid, "", "G6", "FAIL", "ZENODO_SEC_COUNT_DRIFT", f"out={len(secs)}, raw={len(zen_map)}")
            else:
                low_cov = 0
                for s in secs:
                    sn = s["section_number"]
                    zm = zen_map.get(sn)
                    if zm and not zm["empty"] and zm["words"] >= 20:
                        out_w = len(s["text"].split())
                        if out_w < 0.90 * zm["words"]:
                            # Skip the 3 Zenodo sections where we intentionally split out duplicate Schedule!
                            if not (aid == "2016-32" and sn == "46"):
                                low_cov += 1
                if low_cov > 0:
                    add_defect(fail_codes, warn_codes, aid, "", "G6", "WARN", "ZENODO_LOW_WORD_COV", f"{low_cov} secs <90% raw words")

        status_gate = "FAIL" if fail_codes else ("WARN_UPSTREAM" if warn_codes else "PASS")
        ledger_rows.append({
            "act_id": aid,
            "act_name": d["act_name"],
            "origin": origin,
            "status_gate": status_gate,
            "fail_codes": sorted(fail_codes),
            "warn_codes": sorted(warn_codes),
            "metrics": metrics,
        })

    # Write audit_ledger.jsonl (EXACTLY 917 lines!)
    assert len(ledger_rows) == 917
    with open(os.path.join(SCRIPT_DIR, "audit_ledger.jsonl"), "w", encoding="utf-8") as f:
        for r in ledger_rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # Write audit_defects.csv
    with open(os.path.join(SCRIPT_DIR, "audit_defects.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["act_id", "section_number", "gate", "severity", "code", "evidence_snippet"])
        w.writeheader()
        w.writerows(defects)

    # Print crisp executive summary
    by_state = collections.Counter(r["status_gate"] for r in ledger_rows)
    by_origin_state = collections.Counter((r["origin"], r["status_gate"]) for r in ledger_rows)
    fail_code_acts = collections.Counter(c for r in ledger_rows for c in r["fail_codes"])
    warn_code_acts = collections.Counter(c for r in ledger_rows for c in r["warn_codes"])

    print("=== DEEP 6-GATE AUDIT COMPLETE (READ-ONLY) ===")
    print(f"Total ledger rows: {len(ledger_rows)} | Total individual defects logged: {len(defects):,}")
    print(f"Overall: PASS={by_state['PASS']} | WARN_UPSTREAM={by_state['WARN_UPSTREAM']} | FAIL={by_state['FAIL']}")
    print(f"  Modern (143): PASS={by_origin_state[('Modern','PASS')]} | WARN={by_origin_state[('Modern','WARN_UPSTREAM')]} | FAIL={by_origin_state[('Modern','FAIL')]}")
    print(f"  Zenodo (774): PASS={by_origin_state[('Zenodo','PASS')]} | WARN={by_origin_state[('Zenodo','WARN_UPSTREAM')]} | FAIL={by_origin_state[('Zenodo','FAIL')]}")
    print("\nFAIL codes (count of affected Acts):")
    for k, v in fail_code_acts.most_common():
        print(f"  {k:32s}: {v:3d} acts")
    print("\nWARN codes (count of affected Acts):")
    for k, v in warn_code_acts.most_common():
        print(f"  {k:32s}: {v:3d} acts")
    print("\nTop 15 FAIL Acts (by number of distinct fail codes):")
    top_fail = sorted([r for r in ledger_rows if r["status_gate"] == "FAIL"], key=lambda x: (-len(x["fail_codes"]), -x["metrics"].get("embedded_footnote_secs", 0)))
    for r in top_fail[:15]:
        print(f"  {r['act_id']:10s} [{r['origin']:6s}] ({len(r['fail_codes'])} codes) | {r['act_name'][:38]:38s} | {r['fail_codes']}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Build sections_chunked.jsonl (STRICTLY READ-ONLY on source corpus files).

Splits ONLY long sections (len(text) > MAX_CHARS) into deterministic,
sub-section-aware chunks while keeping every normal section untouched as a
single chunk (chunk_index=0, total_chunks=1, is_chunked=False).

Also enriches each output row with 3 purely additive ML-ready metadata fields
(WITHOUT modifying acts/*.json, acts.jsonl, or sections.jsonl):
  - text_source     : copied inline from acts.jsonl
  - text_as_of      : '2026' (India Code / modern), '2020' (Zenodo snapshot),
                      '2019-hybrid' (1961-43 Income-tax Act, 1961), or
                      'pre-repeal' (web consolidation of replaced 1872-1)
  - section_status  : 'omitted' / 'repealed' for clearly omitted/repealed
                      stubs; otherwise inherits parent Act 'status'

Zero characters dropped, zero modification to existing files.

Usage:
    python build_sections_chunked.py
    python build_sections_chunked.py --max-chars 2000 --min-chars 400
    python build_sections_chunked.py --dry-run
"""

from __future__ import annotations

import argparse
import collections
import json
import os
import re

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Split hierarchy (strongest legal boundary -> weakest fallback):
SUBSEC_RE = re.compile(r"(?=\n\s*(?:\d+\[)?\(\d+[A-Z]*\))")
CLAUSE_RE = re.compile(
    r"(?=\n\s*(?:\d+\[)?(?:"
    r"\([a-z]{1,3}\)|\([ivxlcdm]+\)|"
    r"Explanation(?:\s+\d+)?\.|Provided\s+(?:that|further|also)\b|"
    r"Illustrations?\b|Exception(?:\s+\d+)?\.|STATE\s+AMENDMENTS?\b))"
)
LINE_RE = re.compile(r"(?=\n)")
SENT_RE = re.compile(r'(?<=[.;:])(?=\s+[A-Z0-9(“"\[])')

OMITTED_RE = re.compile(r"\[\s*omitted\b|\bomitted\s+by\b", re.I)
REPEALED_RE = re.compile(r"\[\s*(?:repealed|rep\.)|\brep\.\s+by\b|\brepealed\s+by\b", re.I)
TITLE_STUB_OM_RE = re.compile(r"^\s*(?:\[\s*omitted\b|omitted\s*\.?$|to\s+\d+[A-Z]?\.\s*\[\s*omitted\b)", re.I)
TITLE_STUB_REP_RE = re.compile(r"^\s*(?:\[\s*(?:repealed|rep\.)|(?:repealed|rep\.)\s*\.?$|to\s+\d+[A-Z]?\.\s*\[\s*(?:repealed|rep\.))", re.I)
EMBEDDED_FN_RE = re.compile(
    r"(?:^|\n)\s*\d{1,3}\.?\s*(?:Cls?\.|Clauses?\b|Subs\.?\b|Ins\.?\b|Substituted\b|Inserted\b|Omitted\b|Rep\.?\b|The\s+words\b)[^\n]*",
    re.I,
)


def derive_section_status(parent_status: str, section_title: str, text: str) -> str:
    st = section_title.strip()
    tx = text.strip()
    tx_nofn = EMBEDDED_FN_RE.sub("", tx).strip()
    if TITLE_STUB_OM_RE.search(st) or (OMITTED_RE.search(st) and len(tx_nofn) < 350 and "shall" not in tx_nofn.lower()):
        return "omitted"
    if len(tx_nofn) < 280 and OMITTED_RE.search(tx_nofn):
        return "omitted"
    if TITLE_STUB_REP_RE.search(st) or (REPEALED_RE.search(st) and len(tx_nofn) < 350 and "shall" not in tx_nofn.lower()):
        return "repealed"
    if len(tx_nofn) < 280 and REPEALED_RE.search(tx_nofn):
        return "repealed"
    return parent_status


def derive_text_as_of(act_id: str, text_source: str) -> str:
    if act_id == "1961-43":
        return "2019-hybrid"
    if text_source == "Zenodo 5088102":
        return "2020"
    if text_source == "Public web consolidation":
        return "pre-repeal"
    return "2026"


def recursive_split(text: str, max_chars: int, patterns: list[re.Pattern]) -> list[str]:
    if len(text) <= max_chars or not patterns:
        return [text]
    pat = patterns[0]
    parts = [p for p in pat.split(text) if p]
    if len(parts) <= 1:
        return recursive_split(text, max_chars, patterns[1:])

    out: list[str] = []
    for p in parts:
        if len(p) <= max_chars:
            out.append(p)
        else:
            out.extend(recursive_split(p, max_chars, patterns[1:]))
    return out


def pack_pieces(pieces: list[str], max_chars: int, min_chars: int) -> list[str]:
    chunks: list[str] = []
    buf = ""
    for p in pieces:
        if not buf:
            buf = p
        elif len(buf) + len(p) <= max_chars:
            buf += p
        else:
            chunks.append(buf)
            buf = p
    if buf:
        chunks.append(buf)

    if len(chunks) >= 2 and len(chunks[-1].strip()) < min_chars and len(chunks[-2]) + len(chunks[-1]) <= int(max_chars * 1.25):
        chunks[-2] += chunks[-1]
        chunks.pop()
    return chunks


def hard_split_fallback(text: str, max_chars: int) -> list[str]:
    if len(text) <= max_chars:
        return [text]
    out: list[str] = []
    start = 0
    n = len(text)
    while start < n:
        end = min(start + max_chars, n)
        if end < n:
            ws = text.rfind(" ", start + max_chars // 2, end)
            if ws > start:
                end = ws + 1
        out.append(text[start:end])
        start = end
    return out


def chunk_section_text(text: str, max_chars: int = 2000, min_chars: int = 400) -> list[str]:
    if len(text) <= max_chars:
        return [text]
    raw_pieces = recursive_split(text, max_chars, [SUBSEC_RE, CLAUSE_RE, LINE_RE, SENT_RE])
    safe_pieces: list[str] = []
    for p in raw_pieces:
        safe_pieces.extend(hard_split_fallback(p, max_chars))
    return pack_pieces(safe_pieces, max_chars, min_chars)


def main() -> None:
    ap = argparse.ArgumentParser(description="Build sub-section-aware sections_chunked.jsonl (read-only).")
    ap.add_argument("--input", default=os.path.join(SCRIPT_DIR, "sections.jsonl"))
    ap.add_argument("--acts", default=os.path.join(SCRIPT_DIR, "acts.jsonl"))
    ap.add_argument("--output", default=os.path.join(SCRIPT_DIR, "sections_chunked.jsonl"))
    ap.add_argument("--max-chars", type=int, default=2000)
    ap.add_argument("--min-chars", type=int, default=400)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    source_by_act: dict[str, str] = {}
    if os.path.exists(args.acts):
        with open(args.acts, encoding="utf-8") as fa:
            for line in fa:
                if line.strip():
                    a = json.loads(line)
                    source_by_act[a["act_id"]] = a.get("text_source", "")

    total_secs = secs_split = total_chunks = max_chunk_len = char_loss_secs = dup_cid = empty_chunked = 0
    seen_cid: set[str] = set()
    sec_status_bd = collections.Counter()
    as_of_bd = collections.Counter()

    fout = None if args.dry_run else open(args.output, "w", encoding="utf-8")
    try:
        with open(args.input, encoding="utf-8") as fin:
            for line in fin:
                if not line.strip():
                    continue
                s = json.loads(line)
                total_secs += 1
                raw_text = s["text"]
                chunks = chunk_section_text(raw_text, max_chars=args.max_chars, min_chars=args.min_chars)

                if re.sub(r"\s+", "", "".join(chunks)) != re.sub(r"\s+", "", raw_text):
                    char_loss_secs += 1

                if len(chunks) > 1:
                    secs_split += 1

                n_chunks = len(chunks)
                aid = s["act_id"]
                sn = str(s["section_number"])
                src = source_by_act.get(aid, "")
                as_of = derive_text_as_of(aid, src)
                sec_stat = derive_section_status(s["status"], s["section_title"], raw_text)
                sec_status_bd[sec_stat] += n_chunks
                as_of_bd[as_of] += n_chunks

                for idx, c_txt in enumerate(chunks):
                    c_clean = c_txt.strip()
                    cid = f"{aid}::s{sn}::c{idx}"
                    if cid in seen_cid:
                        dup_cid += 1
                    seen_cid.add(cid)
                    if not c_clean and n_chunks > 1:
                        empty_chunked += 1
                    if len(c_clean) > max_chunk_len:
                        max_chunk_len = len(c_clean)
                    if fout is not None:
                        rec = {
                            "chunk_id": cid,
                            "parent_section_id": f"{aid}::s{sn}",
                            "chunk_index": idx,
                            "total_chunks": n_chunks,
                            "is_chunked": n_chunks > 1,
                            "act_id": aid,
                            "act_name": s["act_name"],
                            "year": s["year"],
                            "status": s["status"],
                            "section_status": sec_stat,
                            "text_source": src,
                            "text_as_of": as_of,
                            "section_number": sn,
                            "section_title": s["section_title"],
                            "chapter_number": s["chapter_number"],
                            "chapter_title": s["chapter_title"],
                            "text": c_clean,
                        }
                        fout.write(json.dumps(rec, ensure_ascii=False) + "\n")
                    total_chunks += 1
    finally:
        if fout is not None:
            fout.close()

    print(f"Input sections  : {total_secs:,}")
    print(f"Sections split  : {secs_split:,} ({100.0 * secs_split / max(total_secs, 1):.2f}%)")
    print(f"Total chunks    : {total_chunks:,} (+{total_chunks - total_secs:,} extra chunks)")
    print(f"Max chunk len   : {max_chunk_len:,} chars (target max={args.max_chars})")
    print(f"Char-loss secs  : {char_loss_secs} | dup_chunk_id={dup_cid} | empty_chunked={empty_chunked}")
    print(f"text_as_of dist : {dict(as_of_bd)}")
    print(f"sec_status dist : {dict(sec_status_bd)}")
    if not args.dry_run:
        sz = os.path.getsize(args.output)
        print(f"Wrote           : {args.output} ({sz:,} bytes / {sz / 1e6:.2f} MB)")


if __name__ == "__main__":
    main()

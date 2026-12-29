# Unified Indian Legal Corpus — Frozen Release Report (v2.3.3)

Built cleanly inside `unified_corpus/`. **Zero original files or folders were modified.**

## Final Headline Counts

| Metric | Count |
|---|---:|
| **Unique Acts (`acts/` & `acts.jsonl`)** | **917** |
| **Total Sections (`sections.jsonl`)** | **40,679** *(+43 newly split standalone sections vs. 40,636 in v2.2.1)* |
| **Sub-Section Chunks (`sections_chunked.jsonl`, separate ML export)** | **47,988** *(`4,274` long sections split, `0` char loss, `max=2,398` chars, `66.40 MB`)* |
| **Bidirectional Criminal Mappings (`mappings.jsonl`)** | **2,629** |
| Overlaps merged (Modern + Zenodo) | **91** |
| Exact-title same-year collisions | **0** |
| Duplicate `(act_id, section_number)` pairs | **0** |
| Status / section-count mismatches (`acts.jsonl` vs `sections.jsonl`) | **0 / 0** |

## Quality Gates Summary (`v2.3.1` — Tightened `verify_corpus_deep.py`)

| Check | Result across ALL `917` Acts / `40,679` Sections |
|---|---|
| `EMBEDDED_FOOTNOTE` *(tightened regex incl. `Subs by`, `Ins by`, `Clauses`, `The words and figures`, `For statement of Objects`)* | **`0`** |
| `SWALLOWED_NEXT_SECTION` | **`0`** |
| `SOR_LEAK` (`STATEMENT OF OBJECTS AND REASONS`) | **`0`** |
| `EMBEDDED_SCHEDULE` (Modern **and** Zenodo!) | **`0`** |
| `BANNER_LEAK` / `ZERO_INDEXED_CHAPTER` / `TRUNCATED_CHAPTER_TITLE` | **`0 / 0 / 0`** |
| `PUA/CID` glyph artifacts (`\uf000–\uf8ff`, `(cid:\d+)`) | **`0` in `text`** *(`1` `\uf02a` remains in `1934-2` s.23 `section_title`)* |
| `2025-30` (*Income-tax Act, 2025*) broken titles (`.]` / lowercase start) | **`0`** |
| Leading `PART <ROMAN>` chapter banners inside section bodies | **`0`** |
| `CONSTITUTION-1950` Art. 393 | **`"This Constitution may be called the Constitution of India."`** |
| `1961-43` (*Income-tax Act, 1961*) `s.10` / `s.14` / `s.83–85` / empty non-stub | **`126,656` / `334` / `10,10,10` / `0`** |

- **`verify_corpus_deep.py` ledger:** `PASS=869 | WARN_UPSTREAM=30 | FAIL=18` (`52` defect rows).
  - **All `10` additional `FAIL` rows vs. `v2.2.1` are intentional corrections to buggy raw Zenodo:**
    - `9` `ZENODO_SEC_COUNT_DRIFT`: the 9 Zenodo Acts where we split out missing merged sections (`1940-23`, `1948-16`, `1956-102`, `1957-27`, `1957-62`, `1961-53`, `1968-34`, `1987-53`, `2016-17`).
    - `1` `EMPTY_BODY`: `1887-12` `s.38` (renumbered from misnumbered `s.88` in raw Zenodo).
  - **Remaining `8` `FAIL` rows are identical to `v2.2.1`:** `5` `INT_SECTION_GAP`, `2` `CHAPTER_HEADER_IN_TEXT` (`1961-43` `s.280E` & `2013-30` `s.30` — both legitimate statutory text), `1` `STALE_CHAPTER_NUMBER` (`1961-43` `s.280E`), `1` `TRUNCATED_SECTION_TITLE` (`1872-9` `s.55` ends `"agreed upon"`).
  - **`ZENODO_LOW_WORD_COV` (`19` WARN):** increased from `13` solely because duplicate `3–27` (`1976-13`), duplicate `54` (`1989-39`), `1974 Rules` (`1952-31`), and `THE SCHEDULE` blocks (`1873-5`, `1880-1`, `1937-1`, `1983-48`) were cleanly separated/moved into `supplementary_material.schedules`.

## Legal Status Breakdown (7-Value Enum, NO `"—"` Placeholders)

| Status | Unique Acts | Change vs. v2.3.2 |
|---|---:|---|
| `constitutional` | 1 | — |
| `in_force` | 770 | `−5` (`2006-22`, `2007-43`, `2009-24`, `2009-40`, `2011-5` moved to `spent`) |
| `partly_repealed` | 25 | — |
| `repealed` | 44 | — |
| `replaced` | 69 | — |
| `spent` | 5 | `+5` (5 temporary Delhi Laws Special Provisions Acts expired via sunset clauses) |
| `struck_down` | 3 | — |
| **Total** | **917** | |

## Honest `text_source` Breakdown

| Source | Unique Acts |
|---|---:|
| `India Code` | 142 |
| `Public web consolidation` | 1 |
| `Zenodo 5088102` | 774 *(incl. `1961-43` hybrid backfill)* |

## Cumulative Patch History (`validation_report.json`)

- **`v1.1`:** `empty_fallback_exposed: 701`, `act_def_fixed: 4`, `schedule_blobs_split: 4`, `date_year_fixed: 3`, `titles_fixed: 11`, `chapter_typos_fixed: 80`, `stray_lead_fixed: 11`, `repeal_text_norm: 7`, `statutory_status_fixed: 3`, `files_renamed: 8`.
- **`v2.0`:** `chapter_nums_normalized: 17,104`, `lead_headings_stripped: 8,961`, `reparse_fn_added: 1,056`, `reparse_fn_deduped: 1,401`, `acts_reparsed_swapped: 11`, `mod_fn_secs_cleaned: 850`, `mod_fn_lines_added: 1,584`, `mod_fn_lines_deduped: 1,766`, `ch_banner_stripped: 821`, `titles_recovered: 114`, `act_def_ocr_fixed: 2`, `ita_2025_fixes: 4`.
- **`v2.1`:** `u2015_and_lead_headings_stripped: 245`, `sections_recovered: 13`, `space_gaps_collapsed: 11`, `trailing_chapter_blocks_stripped: 34`, `status_39_applied: 39`, `dup_repealed_tails_stripped: 7`, `rbi_s61_schedule_split: 1`.
- **`v2.1.1`:** `recovered_deduped_and_split: 13`, `rbi_s61_title_cleaned: 1`, `njac_2014_struck_down: 1`, `ita_2025_s2_s3_fixed: 1`, `ita_2025_s4_tail_trimmed: 1`.
- **`v2.2`:** `bloated_sched_titles_trimmed: 19`, `chapter_headers_stripped: 21`, `section_titles_fixed: 6`, `chapter_titles_fixed: 84`, `wrinkles_fixed: 4`, `it_act_1961_sections_filled: 604`, `it_act_1961_embedded_splits: 8`, `it_act_1961_s83_85_fixed: 3`, `trunc_word_re_tightened: 1`.
- **`v2.2.1`:** `it_act_1961_s10_s14_restored: 2`, `it_act_1961_s10_chars_added: 29,023`, `it_act_1961_s14_chars_added: 151`, `it_act_1961_trailing_ch_banners_trimmed: 4`, `it_act_1961_trailing_sub_banners_trimmed: 40`, `it_act_1961_non_stub_lead_nums_stripped: 3`.
- **`v2.3` (`apply_v2_3_fixes.py`):**
  - `merged_hosts_cleaned`: **29** · `merged_sections_split_out`: **43** *(DPDP `42–44`, IR Code `101–104`, IBC `67B–C`, Companies Act `378G/L/ZH/ZS/393A/418A`, Arbitration `29A`, Dowry `8A`, Medical Council `10A–D/19A/20A`, Navy `55A–D/163A`, National Waterways `4–5`, Customs `30A/73A`, TPA `60A`, Wealth-tax `27`, Drugs & Cosmetics `7A`, Dentists `10D`, Maternity Benefit `11A`, Enemy Property `5A–B`, Wildlife `38O/49I/49O`, NHB `18B`)*
  - `constitution_art393_fixed`: **1**
  - `s1887_88_renumbered_to_38`: **1**
  - `dup_tail_stripped`: **3** (`1887-12` s.37 duplicate `40`, `1976-13` s.2 duplicate `3–27`, `1989-39` s.51 duplicate `54` + `FIRST SCHEDULE`)
  - `schedules_moved_from_text`: **6** (`1952-31` s.23 1974 Rules `38,728` chars + `1869-4`, `1873-5`, `1880-1`, `1937-1`, `1983-48` `THE SCHEDULE`)
  - `sor_blocks_stripped`: **6** (`1956-42` s.32, `1988-45` s.72, `2007-51` s.38, `2010-42` s.54, `2017-10` s.126, `2019-20` s.8)
  - `missed_footnotes_moved`: **10** (`1949-10` s.4, `1972-53` s.41/49A, `1999-42` s.35, `1999-47` s.148, `2009-6` s.76A, `2013-18` s.26, `2016-2` s.2, `2017-12` s.150, `2025-30` s.206)
  - `it25_titles_fixed`: **25** · `it25_s407_408_fixed`: **1**
  - `encoding_glyphs_fixed`: **13** (`2025-30` formulas `s.2` → `N = K × (L / M)`, `s.39` → `A × (B / C)`, `s.99` → `A = B × (C / D)` + `\uf02a`→`*`, `\uf02d`→`—`, `(cid:29)`→space)
  - `insurance_1938_lone_pg_nums_stripped`: **63** *(intentionally left `1974-2` s.320 IPC ref `358` & `2025-30` s.19 denominator `2` untouched!)*
  - `part_banners_stripped`: **47**
  - `statuses_fixed`: **3** (`2005-49` → `struck_down`, `1905-4` → `repealed`, `1978-11` → `repealed`)
- **`v2.3.1` (Final Freeze — Surgical Fixes + Separate ML Chunk Export):**
  - `bnss_s58_restored_from_pdf`: **1** (`2023-46` s.58 replaced duplicate s.59 text with verified BNSS PDF s.58 text)
  - `fused_heading_prefixes_stripped`: **3** (`2003-12` `s.53B` `'653B.'`, `2003-12` `s.53N` `'253N.'`, `2013-18` `s.378ZA` `'37ZA.'`)
  - **Separate ML Export (`build_sections_chunked.py` → `sections_chunked.jsonl`, read-only on source files):** `47,988` chunks (`4,274` sections split, `0` char-loss, `0` duplicate `chunk_id`s, `max=2,398` chars, `~66.4 MB`), enriched with `text_source`, `text_as_of` (`2026: 15,389`, `2020: 30,587`, `2019-hybrid: 1,807`, `pre-repeal: 205`), and derived `section_status` (`omitted: 832`, `repealed: 1,703`, `in_force: 38,111`, `replaced: 6,596`, `constitutional: 550`, `partly_repealed: 118`, `struck_down: 78`).
- **`v2.3.2`:** Resolved all `7` remaining `unverified` Acts (`1932-23`, `1948-52`, `1959-42`, `1961-49`, `1967-28`, `1993-41`, `1999-40`) to `repealed` (`unverified = 0`, `repealed = 44`).
- **`v2.3.3`:** Marked the `5` self-expiring Delhi Laws (Special Provisions) Acts (`2006-22`, `2007-43`, `2009-24`, `2009-40`, `2011-5`; `28` sections, `37` chunks) as `spent` (`in_force: 775 → 770`, `spent: 0 → 5`, `repealed_by` remains `null`). Left `2011-20` and `1985-61` untouched as `in_force`.

## Preserved Design Choices & Training Note
- **Train/Val/Test Splitting:** Always split by **`act_id`** (not randomly by section/chunk) so boilerplate passages across Acts (`958` cross-Act duplicates) do not leak across splits.
- **424 sections with State amendments** are preserved inline (not silently dropped).
- **~7,000 footnote bracket markers** (`1[...]`) are preserved to keep links to `supplementary_material.footnotes` inside `acts/*.json` (`8,623` footnotes across `726` Acts, `769` schedules across `374` Acts).
- **Zenodo ~2020 snapshot:** `774` Acts reflect pre-2021 text (e.g., `1995-43` Waqf Act prior to the 2025 amendment).
- **80 Central Acts absent (`missing_acts.csv`):** `9` spent, `1` repealed, `70` active/other outside current Zenodo + Modern PDF scope.
- **5 Gazette commencement edge cases** left unchanged pending primary Gazette verification (documented in `validation_report.json`); the 5 Delhi `spent` Acts were resolved in `v2.3.3`.
- **Known minor `v2.4` parser backlog (deferred from the `v2.3.1` freeze):** `7` of the `10` empty non-stub Zenodo sections are trapped inside their preceding section with OCR/formatting quirks; `9` hyphenated central-Act sections (`-I`/`-O`/`-OA`) remain merged inside their preceding section; `18` `2025-30` (*Income-tax Act, 2025*) sections retain a duplicated prefix fragment at the start of `text`; `7` embedded footnote lines (`1899-2` s.50, `1999-47` s.158, `2025-30` s.280/393–396); `1` PUA `\uf02a` in `1934-2` s.23 `section_title`; `22` trailing footnote-prefixed `PART`/`CHAPTER` banners; and `2` OCR-spaced split titles (`2013-18` s.378L/378ZS).

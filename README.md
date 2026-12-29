<div align="center">

# ⚖️ Indian Central Acts Unified Corpus (`v2.3.1`)
### 917 Central Acts (1838–2026) · 40,679 Sections · 47,988 Lossless ML Chunks · 2,629 Criminal Mappings

<p align="center">
  <b>A unified, audited, machine-readable corpus of Indian Central legislation — combining 142 India Code / Gazette statutes + 1 public web consolidation (2026 ed., incl. Constitution 2026, BNS/BNSS/BSA, DPDP 2023, Labour Codes, Income-tax Act 2025) with 774 Central Acts derived from Sakshi Parashar's Zenodo 5088102 dataset, verified against four official Legislative Department status registries, and packaged with lossless sub-section chunking for Legal NLP, RAG, and reranker training.</b>
</p>

![Acts](https://img.shields.io/badge/Central%20Acts-917%20(1838%E2%80%932026)-1E3A8A.svg?style=for-the-badge)
![Sections](https://img.shields.io/badge/Sections-40%2C679-0369A1.svg?style=for-the-badge)
![ML Chunks](https://img.shields.io/badge/ML%20Chunks-47%2C988%20(Lossless)-0F766E.svg?style=for-the-badge)
![Mappings](https://img.shields.io/badge/Criminal%20Mappings-2%2C629-7C3AED.svg?style=for-the-badge)
![Version](https://img.shields.io/badge/Release-v2.3.1%20(Frozen)-16A34A.svg?style=for-the-badge)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-F59E0B.svg?style=for-the-badge)](https://creativecommons.org/licenses/by/4.0/)

![Footnotes](https://img.shields.io/badge/Footnotes-8%2C623%20(726%20Acts)-475569.svg?style=flat-square)
![Schedules](https://img.shields.io/badge/Schedules-769%20(374%20Acts)-475569.svg?style=flat-square)
![Format](https://img.shields.io/badge/Format-JSON%20%2F%20JSONL-EA580C.svg?style=flat-square&logo=json&logoColor=white)
[![Source: India Code](https://img.shields.io/badge/Source-India%20Code%20%7C%20Gazette%20of%20India-059669.svg?style=flat-square)](https://www.indiacode.nic.in/)
[![Upstream: Zenodo 5088102](https://img.shields.io/badge/Derived%20From-Zenodo%205088102%20(CC%20BY%204.0)-0284C7.svg?style=flat-square&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.5088102)

[![HF JSON](https://img.shields.io/badge/🤗%20Hugging%20Face-150%20Acts%20JSON-FFD21E.svg?style=for-the-badge)](https://huggingface.co/datasets/GSMS-B/indian-legal-knowledge-base-json)
[![HF PDF](https://img.shields.io/badge/🤗%20Hugging%20Face-PDF%20Corpus-FFD21E.svg?style=for-the-badge)](https://huggingface.co/datasets/GSMS-B/indian-legal-knowledge-base-pdf)
[![Kaggle JSON](https://img.shields.io/badge/Kaggle-JSON%20Corpus-20BEFF.svg?style=for-the-badge&logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/gsmsb06/indian-legal-knowledge-base-json)
[![Kaggle PDF](https://img.shields.io/badge/Kaggle-PDF%20Corpus-20BEFF.svg?style=for-the-badge&logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/gsmsb06/indian-legal-knowledge-base-pdf)
[![Internet Archive](https://img.shields.io/badge/Internet%20Archive-JSON%20Mirror-262626.svg?style=for-the-badge&logo=internetarchive&logoColor=white)](https://archive.org/details/indian-legal-knowledge-base-json)
[![MCP Space](https://img.shields.io/badge/Live%20Space-Indian%20Legal%20MCP-DC2626.svg?style=for-the-badge)](https://huggingface.co/spaces/GSMS-B/indian-legal-mcp)

</div>

---

> ### ⚠️ Known Limits (Read First — Engineering Transparency)
> - **Mixed Temporal Freshness:** `142` India Code Modern Acts (`12,226` sections / `15,389` chunks) reflect up to **2026**. All `774` Zenodo-derived Acts = `28,268` sections (`69.5%`) / `32,394` chunks — comprising `773` pure **~2020** Acts (`27,384` sections / **`67.3%`** / `30,587` chunks) plus `1961-43` (`884` sections / `2.2%` / `1,807` chunks **`2019-hybrid`**). `1872-1` Evidence Act is **`pre-repeal`** (`185` sections / `205` chunks). Always filter or badge using `text_as_of` in `data/sections_chunked.jsonl`.
> - **Scope:** Central bare Acts only (`917` Acts). `80` listed Central Acts are absent (`9` spent, `1` repealed, `70` active/other). Subordinate legislation (Rules, Regulations, Circulars, Notifications) and State Acts are not included.
> - **Supplementary Material Location:** All **`8,623` footnotes** (across `726` Acts) and **`769` schedules** (across `374` Acts) live inside `data/acts/*.json` — *not* flattened into `data/sections.jsonl`.
> - **ML Split Rule:** Always split train / val / test **by `act_id`** (not randomly by section/chunk), because `958` cross-Act boilerplate paragraphs repeat identically across statutes.
> - **Not Legal Advice:** Built for research, NLP/ML, RAG, and developer tooling. Verify operative provisions against the certified Gazette of India.

---

## 🔗 Companion Ecosystem & Cross-References

| Resource | Platform Links | What It Contains |
|---|---|---|
| **Indian Legal Knowledge Base (JSON, 150 Acts)** | [🤗 Hugging Face](https://huggingface.co/datasets/GSMS-B/indian-legal-knowledge-base-json) · [📊 Kaggle](https://www.kaggle.com/datasets/gsmsb06/indian-legal-knowledge-base-json) · [🐙 GitHub](https://github.com/GSMS-B/indian-legal-knowledge-base-json) · [🗄️ Internet Archive](https://archive.org/details/indian-legal-knowledge-base-json) | Core 150 modern & criminal statutes (`sections.json`, `v3.2.0`) |
| **Indian Legal Knowledge Base (Source PDFs)** | [🤗 Hugging Face](https://huggingface.co/datasets/GSMS-B/indian-legal-knowledge-base-pdf) · [📊 Kaggle](https://www.kaggle.com/datasets/gsmsb06/indian-legal-knowledge-base-pdf) · [🐙 GitHub](https://github.com/GSMS-B/indian-legal-knowledge-base-pdf) | Original India Code, Gazette of India & source PDFs |
| **Zenodo Archive (150-Act JSON v3.2.0)** | [Latest — 10.5281/zenodo.25677267](https://doi.org/10.5281/zenodo.25677267) · [v3.2.0 — 10.5281/zenodo.25705182](https://doi.org/10.5281/zenodo.25705182) · [v3.1.0 — 10.5281/zenodo.25677268](https://doi.org/10.5281/zenodo.25677268) | Archival DOI snapshots |
| **Live Indian Legal MCP Server** | [⚡ HF Space](https://huggingface.co/spaces/GSMS-B/indian-legal-mcp) | Queryable Model Context Protocol server for AI agents |
| **Upstream Annotated Central Acts (2021)** | [🏛️ Zenodo 5088102](https://doi.org/10.5281/zenodo.5088102) · [Concept DOI 5088101](https://doi.org/10.5281/zenodo.5088101) | Original 858 Central Acts (1838–2020) by **Sakshi Parashar** (CC BY 4.0) |

---

## 📊 Corpus at a Glance (`v2.3.1`)

| Metric | Verified Count |
|---|---:|
| **Unique Central Acts (`data/acts/` & `data/acts.jsonl`)** | **917** *(spanning 1838–2026)* |
| **Total Sections (`data/sections.jsonl`)** | **40,679** *(`42.11M` chars / ~`10.5M` tokens)* |
| **Lossless ML Chunks (`data/sections_chunked.jsonl`)** | **47,988** *(`4,274` long sections split; `max=2,398` chars; `0` char loss)* |
| **Bidirectional Criminal Mappings (`data/mappings.jsonl`)** | **2,629** *(`BNS↔IPC`, `BNSS↔CrPC`, `BSA↔IEA`)* |
| **Footnotes (`data/acts/*.json`)** | **8,623** *(across `726` Acts)* |
| **Schedules (`data/acts/*.json`)** | **769** *(across `374` Acts)* |
| **Duplicate `(act_id, section_number)` / Count / Status Mismatches** | **0 / 0 / 0** |
| **Section Length Profile (non-empty)** | median **`620`** chars · p95 **`3,187`** chars · max **`126,656`** chars (`1961-43` s.10 → `75` chunks) |

### Legal Status Breakdown (`917` Acts — 7-Value Enum)

| Status | Acts | Notes |
|---|---:|---|
| `in_force` | **775** | Active statutes (incl. 5 Delhi Laws Acts flagged *Spent* on official lists — see `validation_report.json`) |
| `replaced` | **69** | Superseded by a successor enactment (e.g., IPC/CrPC/IEA, Income-tax Act 1961) |
| `repealed` | **37** | Repealed without direct successor (incl. `1905-4`, `1978-11` moved from `replaced` in `v2.3`) |
| `partly_repealed` | **25** | Amendment/repeal Acts with partial ongoing/repealed provisions |
| `unverified` | **7** | Insufficient primary evidence to assign definitively |
| `struck_down` | **3** | `1983-39` (IMDT Act), `2005-49` (NTT Act), `2014-40` (NJAC Act) — with SC citations |
| `constitutional` | **1** | `CONSTITUTION-1950` (Constitution of India, 2026 edition) |

### Source & Freshness Breakdown

| `text_source` | Acts | Sections | Chunks | `text_as_of` |
|---|---:|---:|---:|---|
| `India Code` | **142** | **12,226** | **15,389** | `2026` |
| `Public web consolidation` (`1872-1` IEA) | **1** | **185** | **205** | `pre-repeal` |
| `Zenodo 5088102` (incl. `1961-43` hybrid backfill) | **774** | **28,268** | **32,394** | `2020` (`30,587` chunks) · `2019-hybrid` (`1,807` chunks for `1961-43`) |

---

## 📁 Repository Structure

```text
.
├── README.md                        # Dataset documentation & quick-start guide
├── LICENSE                          # Creative Commons Attribution 4.0 International (CC BY 4.0)
├── .gitattributes                   # Git LFS rules for large JSONLs and images
├── .gitignore                       # Excludes scratch/cache/temp files
├── .zenodo.json                     # Archival metadata & DOI relations for Zenodo
├── data/
│   ├── acts/                        # 917 standalone Act JSONs (67.1 MB; includes footnotes & schedules)
│   ├── acts.jsonl                   # 917 Act-level metadata rows (0.81 MB)
│   ├── sections.jsonl               # 40,679 flat whole-section rows (54.2 MB, Git LFS)
│   ├── sections_chunked.jsonl       # 47,988 lossless sub-section ML chunks (66.4 MB, Git LFS)
│   └── mappings.jsonl               # 2,629 bidirectional criminal concordance mappings (2.1 MB)
├── reports/
│   ├── BUILD_REPORT.md              # Full release notes, v1.1 -> v2.3.1 patch log & known limits
│   ├── validation_report.json       # Machine-readable metrics, counts & upstream caveats
│   ├── field_statistics.csv         # Per-field fill rates across all 917 Acts
│   ├── audit_ledger.jsonl           # 917-row deterministic 6-gate audit ledger
│   └── audit_defects.csv            # Remaining flagged items (52 rows)
└── scripts/
    ├── build_sections_chunked.py    # Read-only chunker (pass --input data/sections.jsonl --acts data/acts.jsonl --output data/sections_chunked.jsonl)
    └── verify_corpus_deep.py        # 6-gate verifier (expects original annotatedCentralActs/ layout alongside it)
```

---

## 🧬 Data Schema

### 1. Per-Act JSON (`data/acts/*.json`) — 14 Uniform Keys
`act_id`, `act_name`, `year`, `act_number`, `enactment_date`, `act_definition`, `status`, `repealed_by`, `replaced_by`, `text_source`, `source_file`, `total_sections`, `sections`, `supplementary_material`

- Each element of `sections`: `section_number`, `section_title`, `chapter_number`, `chapter_title`, `text`.
- `supplementary_material`: `footnotes`, `schedules`, `annexures`, `appendices`, `forms` (all 5 keys present on 100% of Acts; `{}` if empty).

### 2. Flat Sections (`data/sections.jsonl`) — 9 Keys
`act_id`, `act_name`, `year`, `status`, `section_number`, `section_title`, `chapter_number`, `chapter_title`, `text`

### 3. ML-Ready Sub-Section Chunks (`data/sections_chunked.jsonl`) — 17 Keys
Adds deterministic chunking + **3 purely additive ML fields** without modifying raw `text`:
- `chunk_id` (e.g., `1961-43::s10::c0`), `parent_section_id` (`1961-43::s10`), `chunk_index`, `total_chunks`, `is_chunked`
- `text_source` (`India Code` | `Zenodo 5088102` | `Public web consolidation`)
- `text_as_of` (`2026` | `2020` | `2019-hybrid` | `pre-repeal`)
- `section_status` (`omitted`: `832`, `repealed`: `1,657`, `in_force`: `38,111`, `replaced`: `6,596`, `constitutional`: `550`, `partly_repealed`: `118`, `struck_down`: `78`, `unverified`: `46`)

### 4. Bidirectional Criminal Mappings (`data/mappings.jsonl`) — 7 Keys
`direction` (`bns_to_ipc`: 544 · `ipc_to_bns`: 569 · `bnss_to_crpc`: 583 · `crpc_to_bnss`: 557 · `bsa_to_iea`: 186 · `iea_to_bsa`: 190), `id`, `lookup_key`, `status`, `mapping_statement`, `source`, `target`

---

## 🛠️ Sources, Registry PDFs & Methodology

### Primary Sources
1. **Official India Code & Gazette of India** (`indiacode.nic.in`, Legislative Department, Ministry of Law and Justice, Government of India) — 142 modern statutes, including the Constitution of India (2026 ed.), BNS/BNSS/BSA 2023, DPDP Act 2023, 4 Labour Codes, Income-tax Act 2025, and **57 India Code Central Acts enacted 2020–2026** (`68` total incl. `11` Zenodo 2020 Acts; `54` in 2021–2026).
2. **Upstream Annotated Central Acts Dataset (774 Acts derived)** — **Sakshi Parashar (2021)**, *An annotated dataset of Central Acts enacted by the Indian Parliament for legal research*, Zenodo, DOI [`10.5281/zenodo.5088102`](https://doi.org/10.5281/zenodo.5088102) (Concept DOI: [`10.5281/zenodo.5088101`](https://doi.org/10.5281/zenodo.5088101), CC BY 4.0; 858 Central Acts 1838–2020 extracted with `pdfminer.six`).
3. **Public Web Consolidation (`1872-1`)** — Indian Evidence Act, 1872 (`pre-repeal`, marked `replaced` by BSA 2023).
4. **NCRB *Sankalan* Transition Tables** — source of the 6 audited bidirectional criminal concordance tables (`2,629` records).

### Four Official Legislative Department Status / Registry PDFs Used
Legal status reconciliation (`in_force`, `repealed`, `replaced`, `partly_repealed`, `struck_down`) cross-checked Act number, year, and title against all four official Legislative Department PDFs:

| Registry PDF Filename | Purpose |
|---|---|
| `alphabetical_list_of_central_acts.pdf` | Official alphabetical list of Central Acts (cross-check for active/spent listings) |
| `chronological_list_of_central_acts.pdf` | Official chronological list with footnotes (e.g., SC struck-down note on `2005-49` NTT Act, `1983-39` IMDT Act) |
| `List_of_Repealed_Acts_1950-May2014.pdf` | Repealed Acts register (1950 – May 2014) — *never applied blindly* (checked against current lists to avoid false repeals of live Acts like Army Act 1950, Air Force Act 1950, RPA 1950) |
| `List_of_Repealed_Laws_June2014-December2026.pdf` | Repealed laws register (June 2014 – December 2026) |

### Key Cleaning & Quality Highlights (`v1.1` → `v2.3.1`)
- Merged **91 overlapping Acts** deterministically (preferring newer India Code editions where applicable).
- **Split 43 missing merged sections** across 29 host sections (DPDP `42–44`, IR Code `101–104`, IBC `67B–C`, Companies `378G/L/ZH/ZS/393A/418A`, Arbitration `29A`, Dowry `8A`, Customs `30A/73A`, Wildlife `38O/49I/49O`, etc.).
- **Backfilled `1961-43` (*Income-tax Act, 1961*)** cleanly from the Finance Act 2019 India Code PDF (`537 → 0` empty non-stub sections; `s.10` restored to `126,656` chars, `s.14` to `334` chars, `s.83–85` cleaned to `[Omitted.]`).
- **Fixed critical errors:** `CONSTITUTION-1950` Art. 393, `BNSS` `s.58` (was duplicate of `s.59`), `1887-12` `s.88→38` & dup `s.40`, `1976-13` `s.2` dup `s.3–27`, `1952-31` `s.23` 1974 Rules moved to `schedules`, `1989-39` `s.51` dup `s.54`, `6` `STATEMENT OF OBJECTS AND REASONS` blocks stripped, `10` missed footnotes moved to `footnotes`, `25` `2025-30` titles + `s.407/408` split + `3` PUA formulas (`N = K × (L / M)`, `A × (B / C)`, `A = B × (C / D)`), `47` leading `PART` banners, `63` `1938-4` lone page numbers, and `3` fused prefixes (`653B.`, `253N.`, `37ZA.`).
- **Zero-risk chunk export:** `scripts/build_sections_chunked.py` produces `47,988` lossless chunks (`0` dropped chars, `0` duplicate IDs, `max=2,398` chars) without mutating raw text.

---

## ⚡ Quick Start (Python)

```python
import json

# 1. Load ML-ready sub-section chunks (recommended for RAG, embeddings & rerankers)
chunks = []
with open("data/sections_chunked.jsonl", encoding="utf-8") as f:
    for line in f:
        row = json.loads(line)
        # Example: keep only active/operative chunks from 2026 India Code sources
        if row["section_status"] not in ("omitted", "repealed") and row["text_as_of"] == "2026":
            chunks.append(row)
print(f"Operative 2026 chunks: {len(chunks):,}")

# 2. Load full footnotes & schedules for any Act (stored in data/acts/*.json)
with open("data/acts/1961-43_the_income_tax_act_1961.json", encoding="utf-8") as f:
    it61 = json.load(f)
print("IT61 footnotes:", len(it61["supplementary_material"]["footnotes"]))
print("IT61 schedules:", len(it61["supplementary_material"]["schedules"]))

# 3. Query bidirectional criminal concordance mappings (IPC -> BNS)
with open("data/mappings.jsonl", encoding="utf-8") as f:
    ipc_302 = next(
        json.loads(l) for l in f
        if '"ipc_to_bns"' in l and '"lookup_key": "302"' in l
    )
print(ipc_302["mapping_statement"])
```

---

## 📜 License, Attribution & Citation

- **License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). Free for academic, civic, and commercial use with attribution.
- **Underlying Statute Texts:** Public records of the Government of India (India Code / Gazette of India / Legislative Department).
- **Upstream Dataset Credit:** This corpus builds upon and cleans 774 Central Acts originally collected and released by **Sakshi Parashar (2021)** under CC BY 4.0. Please cite **both** datasets in research publications:

```bibtex
@dataset{parashar_2021_annotated_central_acts,
  author       = {Parashar, Sakshi},
  title        = {An annotated dataset of Central Acts enacted by the Indian Parliament for legal research},
  year         = {2021},
  publisher    = {Zenodo},
  version      = {v1},
  doi          = {10.5281/zenodo.5088102},
  url          = {https://doi.org/10.5281/zenodo.5088102}
}

@dataset{bugatha_2026_indian_central_acts_unified,
  author       = {Bugatha, Ganasyam Mani Sankar},
  title        = {Indian Central Acts Unified Corpus (v2.3.1): 917 Acts, 40,679 Sections \& 47,988 Lossless ML Chunks},
  year         = {2026},
  version      = {v2.3.1},
  license      = {CC-BY-4.0},
  note         = {Maintained independently by GSMS-B. Incorporates 774 Central Acts derived from Parashar (2021), Zenodo DOI: 10.5281/zenodo.5088102.}
}
```

> **Related Paper (Upstream Dataset):** Parashar, S. et al. (2023). *CASRank: A ranking algorithm for legal statute retrieval*. DOI: [`10.1007/s11042-023-15464-0`](https://doi.org/10.1007/s11042-023-15464-0).

---

<div align="center">
  <sub>Independently curated and maintained by <b>Ganasyam Mani Sankar Bugatha (<a href="https://github.com/GSMS-B">GSMS-B</a>)</b> · Not legal advice · Verify against the official Gazette of India.</sub>
</div>

<div align="center">

# ⚖️ Indian Legal: Central Acts Corpus
### 917 Indian Central Acts (1838–2026) · 40,679 Sections · 47,988 Smaller Reading Chunks · 2,629 Old-to-New Criminal Law Mappings

<p align="center">
  <b>A free, clean, easy-to-use collection of 917 Indian Central Acts (1838–2026) in JSON and JSONL format — covering criminal, constitutional, civil, contract, property, corporate, banking, finance, taxation, labour, cyber, data privacy, telecom, intellectual property, environment, health, family, transport, and public welfare laws.</b>
</p>

![Acts](https://img.shields.io/badge/Central%20Acts-917%20(1838%E2%80%932026)-1E3A8A.svg?style=for-the-badge)
![Sections](https://img.shields.io/badge/Sections-40%2C679-0369A1.svg?style=for-the-badge)
![Chunks](https://img.shields.io/badge/Smaller%20Chunks-47%2C988-0F766E.svg?style=for-the-badge)
![Mappings](https://img.shields.io/badge/Criminal%20Mappings-2%2C629-7C3AED.svg?style=for-the-badge)
![Version](https://img.shields.io/badge/Version-v2.3.3-16A34A.svg?style=for-the-badge)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-F59E0B.svg?style=for-the-badge)](https://creativecommons.org/licenses/by/4.0/)

[![PyPI: indian-legal](https://img.shields.io/badge/PyPI-indian--legal-3775A9.svg?style=for-the-badge&logo=pypi&logoColor=white)](https://pypi.org/project/indian-legal/)

[![Zenodo Concept DOI](https://img.shields.io/badge/DOI%20%28Latest%29-10.5281%2Fzenodo.25781126-0A66C2.svg?style=flat-square&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.25781126)
[![Zenodo v2.3.3 DOI](https://img.shields.io/badge/DOI%20%28v2.3.3%29-10.5281%2Fzenodo.25781127-1E3A8A.svg?style=flat-square&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.25781127)
[![Source: India Code](https://img.shields.io/badge/Source-India%20Code%20%7C%20Gazette%20of%20India-059669.svg?style=flat-square)](https://www.indiacode.nic.in/)
[![Derived From: Zenodo 5088102](https://img.shields.io/badge/Derived%20From-Zenodo%205088102%20(CC%20BY%204.0)-0284C7.svg?style=flat-square&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.5088102)
![Footnotes](https://img.shields.io/badge/Footnotes-8%2C623%20(726%20Acts)-475569.svg?style=flat-square)
![Schedules](https://img.shields.io/badge/Schedules-769%20(374%20Acts)-475569.svg?style=flat-square)
![Format](https://img.shields.io/badge/Format-JSON%20%2F%20JSONL-EA580C.svg?style=flat-square&logo=json&logoColor=white)

</div>

---

## 📖 What Is This Dataset?

Indian laws are normally published as long PDF documents that are hard for computers, search tools, and AI apps to read. This dataset brings **917 Indian Central Acts** (from 1838 to 2026) together into one clean, organized set of JSON and JSONL files.

You can use it for:
- **Legal search and AI apps (RAG / chatbots)** — find the exact section of an Act quickly.
- **Training or fine-tuning AI models** — search models, rerankers, summarizers, and legal Q&A models.
- **Research and analysis** — compare old laws and new laws (like IPC vs BNS), check which laws are still active, and browse Acts from 1838 to 2026.

---

## 📊 What's Inside?

| File / Folder | What It Contains | Count | Size |
|---|---|---:|---:|
| `data/acts/` | One full JSON file per Act (also holds footnotes & schedules) | **917 files** | 67.1 MB |
| `data/acts.jsonl` | One short summary line per Act (name, year, legal status, source) | **917 rows** | 0.81 MB |
| `data/sections.jsonl` | Every section of every Act in one simple table | **40,679 rows** | 54.2 MB |
| `data/sections_chunked.jsonl` | A separate copy where very long sections are cut into smaller readable pieces for AI tools | **47,988 rows** | 66.4 MB |
| `data/mappings.jsonl` | Old-to-new criminal law section links (`IPC ↔ BNS`, `CrPC ↔ BNSS`, `IEA ↔ BSA`) | **2,629 rows** | 2.1 MB |
| `reports/` | Summary report, stats CSV, and automated check results | **5 files** | — |
| `scripts/` | Python scripts to rebuild chunks or re-run checks | **2 files** | — |

### What Do "Footnotes" and "Schedules" Mean Here?
- **Footnotes (`8,623` entries inside `726` Acts):** The small notes printed at the bottom of India Code pages (for example, showing when a word was changed or added by an Amendment Act). *Where to find them:* inside each Act's individual JSON file in `data/acts/`, not in `data/sections.jsonl` (so the main table stays simple).
- **Schedules (`769` entries inside `374` Acts):** The extra lists, tables, or forms attached at the end of many Acts (for example, lists of items, fee tables, or standard forms). *Where to find them:* also inside each Act's individual JSON file in `data/acts/`, not in `data/sections.jsonl`.

### Legal Status of the 917 Acts

| Status | Number of Acts | Plain Meaning |
|---|---:|---|
| `in_force` | **770** | Currently active law |
| `replaced` | **69** | Replaced by a newer Act (for example, IPC → BNS, Income-tax Act 1961 → 2025) |
| `repealed` | **44** | Cancelled / removed by Parliament (with no direct replacement Act; includes 7 historical amending Acts verified in v2.3.2) |
| `partly_repealed` | **25** | Amendment Acts where only some parts were later cancelled |
| `spent` | **5** | Temporary Acts whose own expiry date has passed (the 2006–2011 Delhi Laws Special Provisions Acts; no separate repealing Act) |
| `struck_down` | **3** | Cancelled by the Supreme Court of India (`IMDT Act 1983`, `NTT Act 2005`, `NJAC Act 2014`) |
| `constitutional` | **1** | The Constitution of India (2026 edition) |

---

## 📁 Folder Structure

```text
.
├── README.md                        # This guide
├── LICENSE                          # CC BY 4.0 license
├── .gitattributes                   # Git LFS rules for large files
├── .gitignore                       # Ignores cache/temp files
├── .zenodo.json                     # Metadata for Zenodo archive
├── data/
│   ├── acts/                        # 917 individual Act JSON files (includes footnotes & schedules)
│   ├── acts.jsonl                   # One summary row per Act (917 rows)
│   ├── sections.jsonl               # One row per section (40,679 rows, Git LFS)
│   ├── sections_chunked.jsonl       # Smaller pieces for AI tools (47,988 rows, Git LFS)
│   └── mappings.jsonl               # Criminal law old-to-new links (2,629 rows)
├── reports/
│   ├── BUILD_REPORT.md              # Full build notes & version history
│   ├── validation_report.json       # Machine-readable summary stats
│   ├── field_statistics.csv         # How often each field is filled
│   ├── audit_ledger.jsonl           # Automated check result per Act
│   └── audit_defects.csv            # Remaining flagged items (52 rows)
└── scripts/
    ├── build_sections_chunked.py    # Pass --input data/sections.jsonl --acts data/acts.jsonl --output data/sections_chunked.jsonl
    └── verify_corpus_deep.py        # Automated checker (expects original source layout)
```

---

## 🧬 Data Schema (With Real Examples)

### 1. `data/sections.jsonl` — One Section per Line (Example: BNS Section 103, Murder)
```json
{
  "act_id": "2023-45",
  "act_name": "Bharatiya Nyaya Sanhita, 2023",
  "year": 2023,
  "status": "in_force",
  "section_number": "103",
  "section_title": "Punishment for murder",
  "chapter_number": "VI",
  "chapter_title": "OF OFFENCES AFFECTING THE HUMAN BODY",
  "text": "(1) Whoever commits murder shall be punished with death or\nimprisonment for life, and shall also be liable to fine.\n(2) When a group of five or more persons acting in concert commits murder on the ground of race,\ncaste or community, sex, place of birth, language, personal belief or any other similar ground each\nmember of such group shall be punished with death or with imprisonment for life, and shall also be liable\nto fine."
}
```

### 2. `data/sections_chunked.jsonl` — Same Section, Split Into Smaller Pieces for AI Tools
Normal sections (like BNS 103) stay as one piece (`is_chunked: false`). Very long sections are cut into smaller pieces under ~2,000 characters so AI tools don't cut them off. It also adds three extra helper fields:
- `text_source` — where this text came from (`India Code`, `Zenodo 5088102`, or `Public web consolidation`).
- `text_as_of` — how recent the text is (`2026`, `2020`, `2019-hybrid`, or `pre-repeal`).
- `section_status` — marks individual sections that are `omitted` or `repealed` even when the Act itself is still active.

```json
{
  "chunk_id": "2023-45::s103::c0",
  "parent_section_id": "2023-45::s103",
  "chunk_index": 0,
  "total_chunks": 1,
  "is_chunked": false,
  "act_id": "2023-45",
  "act_name": "Bharatiya Nyaya Sanhita, 2023",
  "year": 2023,
  "status": "in_force",
  "section_status": "in_force",
  "text_source": "India Code",
  "text_as_of": "2026",
  "section_number": "103",
  "section_title": "Punishment for murder",
  "chapter_number": "VI",
  "chapter_title": "OF OFFENCES AFFECTING THE HUMAN BODY",
  "text": "(1) Whoever commits murder shall be punished with death or\nimprisonment for life, and shall also be liable to fine.\n(2) When a group of five or more persons acting in concert commits murder on the ground of race,\ncaste or community, sex, place of birth, language, personal belief or any other similar ground each\nmember of such group shall be punished with death or with imprisonment for life, and shall also be liable\nto fine."
}
```

### 3. `data/acts/*.json` — Full File for Each Act
Contains the exact same Act details (`act_id`, `act_name`, `year`, `act_number`, `enactment_date`, `act_definition`, `status`, `repealed_by`, `replaced_by`, `text_source`, `source_file`, `total_sections`), its list of `sections`, plus `supplementary_material` containing `footnotes`, `schedules`, `annexures`, `appendices`, and `forms`.

### 4. `data/mappings.jsonl` — Old-to-New Criminal Law Links (Example: IPC 302 → BNS 103)
Covers all 6 directions: `bns_to_ipc` (544), `ipc_to_bns` (569), `bnss_to_crpc` (583), `crpc_to_bnss` (557), `bsa_to_iea` (186), and `iea_to_bsa` (190).
```json
{
  "direction": "ipc_to_bns",
  "id": "IPC-302",
  "lookup_key": "302",
  "status": "Change",
  "mapping_statement": "Indian Penal Code, 1860 Section 302 'Punishment for murder' corresponds to Bharatiya Nyaya Sanhita, 2023 Section 103 'Punishment for murder' under CHAPTER VI OF OFFENCES AFFECTING THE HUMAN BODY with amendments (Change).",
  "source": {
    "act": "Indian Penal Code, 1860",
    "section": "302",
    "sub_section": null,
    "title": "Punishment for murder",
    "chapter": "CHAPTER XVI OF OFFENCES AFFECTING THE HUMAN BODY"
  },
  "target": {
    "act": "Bharatiya Nyaya Sanhita, 2023",
    "section": "103",
    "sub_section": null,
    "title": "Punishment for murder",
    "chapter": "CHAPTER VI OF OFFENCES AFFECTING THE HUMAN BODY"
  }
}
```

---

## ⚡ Quick Start (Recommended: `indian-legal` Python Package)

Use the zero-dependency companion package **[`indian-legal`](https://pypi.org/project/indian-legal/)** to query all 917 Acts, 40,679 sections, 47,988 chunks, and 2,629 mappings offline with SQLite FTS5 search, live progress bars, and CSV/JSON/JSONL export:

```bash
pip install indian-legal
```

```python
import indian_legal as il

il.download()  # downloads once (123.54 MB) from Hugging Face with GitHub fallback
print(il.get_section("BNS", 103)["citation"])
print(il.search("apprehending arrest", act="BNSS", top_k=5)[0]["section_title"])
print(il.compare_sections("ipc_to_bns", 302)[0]["mapping_statement"])
```

### Or Use Raw Files Directly (Tested Python Code)

```python
import json

# 1. Load the list of all 917 Acts
acts = [json.loads(line) for line in open("data/acts.jsonl", encoding="utf-8")]
print("Total Acts:", len(acts))

# 2. Look up BNS Section 103 (Punishment for murder)
with open("data/sections.jsonl", encoding="utf-8") as f:
    for line in f:
        row = json.loads(line)
        if row["act_id"] == "2023-45" and row["section_number"] == "103":
            print(row["section_title"], "->", row["text"][:100], "...")
            break

# 3. Load smaller chunks for AI/RAG apps (skip omitted or repealed sections)
with open("data/sections_chunked.jsonl", encoding="utf-8") as f:
    active_chunks = [
        json.loads(line)
        for line in f
        if json.loads(line)["section_status"] not in ("omitted", "repealed")
    ]
print("Active chunks ready for AI/RAG:", len(active_chunks))

# 4. Load footnotes and schedules for a single Act
it61 = json.load(open("data/acts/1961-43_the_income_tax_act_1961.json", encoding="utf-8"))
print("Footnotes:", len(it61["supplementary_material"]["footnotes"]))
print("Schedules:", len(it61["supplementary_material"]["schedules"]))

# 5. Find what IPC 302 became in BNS
with open("data/mappings.jsonl", encoding="utf-8") as f:
    for line in f:
        m = json.loads(line)
        if m["direction"] == "ipc_to_bns" and m["lookup_key"] == "302":
            print(m["mapping_statement"])
            break
```

---

## 🛠️ Sources & How It Was Built

This corpus combines two main collections into one uniform format (merging 91 overlapping Acts and keeping the newer version whenever both existed):

1. **My Modern Indian Laws Collection (143 Acts)** — `142` Acts parsed from official **India Code** / **Gazette of India** PDFs (including the 2026 Constitution, BNS/BNSS/BSA, DPDP Act 2023, the 4 Labour Codes, Income-tax Act 2025, and 57 Acts from 2020–2026), plus `1` public web copy of the replaced Indian Evidence Act, 1872 (`1872-1`).
2. **Annotated Central Acts Dataset (774 Acts)** — Derived from **Sakshi Parashar (2021)**, *An annotated dataset of Central Acts enacted by the Indian Parliament for legal research* (Zenodo DOI: [`10.5281/zenodo.5088102`](https://doi.org/10.5281/zenodo.5088102), CC BY 4.0). The missing sections of the Income-tax Act, 1961 (`1961-43`) were filled from the 2019 India Code PDF.
3. **Criminal Law Mapping Tables (2,629 links)** — Based on the official **NCRB *Sankalan*** transition tables.
4. **Legal Status Reference PDFs (Legislative Department, Ministry of Law and Justice, GoI):**
   - `alphabetical_list_of_central_acts.pdf`
   - `chronological_list_of_central_acts.pdf`
   - `List_of_Repealed_Acts_1950-May2014.pdf` *(checked against current lists before marking anything repealed)*
   - `List_of_Repealed_Laws_June2014-December2026.pdf`

---

## 🔗 Other Related Datasets & Links

| Resource | Links |
|---|---|
| **Companion Python Package & CLI (`indian-legal`)** | [PyPI](https://pypi.org/project/indian-legal/) · [GitHub](https://github.com/GSMS-B/indian-legal) · [API Docs](https://github.com/GSMS-B/indian-legal/blob/main/docs/API_REFERENCE.md) |
| **This Dataset on Zenodo (917-Act Corpus)** | [Latest (Concept DOI: `10.5281/zenodo.25781126`)](https://doi.org/10.5281/zenodo.25781126) · [v2.3.3 (`10.5281/zenodo.25781127`)](https://doi.org/10.5281/zenodo.25781127) |
| **Indian Legal Knowledge Base (150-Act JSON Corpus)** | [Hugging Face](https://huggingface.co/datasets/GSMS-B/indian-legal-knowledge-base-json) · [Kaggle](https://www.kaggle.com/datasets/gsmsb06/indian-legal-knowledge-base-json) · [GitHub](https://github.com/GSMS-B/indian-legal-knowledge-base-json) · [Internet Archive](https://archive.org/details/indian-legal-knowledge-base-json) · [Zenodo Latest (`25677267`)](https://doi.org/10.5281/zenodo.25677267) · [v3.2.1 (`25780007`)](https://doi.org/10.5281/zenodo.25780007) |
| **Indian Legal Knowledge Base (Source PDFs)** | [Hugging Face](https://huggingface.co/datasets/GSMS-B/indian-legal-knowledge-base-pdf) · [Kaggle](https://www.kaggle.com/datasets/gsmsb06/indian-legal-knowledge-base-pdf) · [GitHub](https://github.com/GSMS-B/indian-legal-knowledge-base-pdf) |
| **Live Indian Legal MCP Server** | [Hugging Face Space](https://huggingface.co/spaces/GSMS-B/indian-legal-mcp) |
| **Upstream Zenodo Dataset (Sakshi Parashar, 2021)** | [Zenodo 5088102](https://doi.org/10.5281/zenodo.5088102) · [Concept DOI 5088101](https://doi.org/10.5281/zenodo.5088101) |

---

## ⚠️ Limitations (Simple & Honest)

- **Some Acts reflect older text (up to around 2020):** Most of the 774 Acts from the Zenodo dataset (`773` Acts, about 67% of sections) represent the law up to around **2020**. The Income-tax Act, 1961 is from **2019**. The 142 India Code Acts reflect updates up to **2026**. Check `text_as_of` in `data/sections_chunked.jsonl` to see how recent any section is.
- **Not every Indian law is here:** This covers **917 Central Acts**. About `80` older or smaller Central Acts are not included. State Acts, Rules, Circulars, and Gazette Notifications are also not included.
- **Occasional parsing errors may remain:** Because these files were extracted automatically from long, complex PDF documents, small parsing, formatting, or spacing errors may still appear in isolated sections. Always double-check important provisions against the official PDFs.
- **Some State changes are inside central text:** About 417 sections still include State amendment notes inside the same text box (for example, in CrPC, Stamp Act, and Forest Act).
- **If you are training an AI model:** Keep all sections of the same Act together in either train OR test (split by `act_id`), because similar standard lines repeat across different Acts.
- **Not legal advice:** This dataset is for learning, research, and software/AI projects. Always double-check against the official Gazette of India before relying on a law in real life.

---

## 📜 License, Credits & How to Cite

- **License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE) — free to use, share, and build on with credit.
- **Underlying laws:** Public records of the Government of India (India Code / Gazette of India / Legislative Department).
- **This Dataset (917-Act Central Acts Corpus) Zenodo DOIs:**
  - **All Versions (Concept DOI — always latest):** `https://doi.org/10.5281/zenodo.25781126`
  - **Version `v2.3.3` DOI:** `https://doi.org/10.5281/zenodo.25781127`
- **Indian Legal Knowledge Base (150-Act JSON Corpus) Zenodo DOIs:**
  - **All Versions (Concept DOI — always latest):** `https://doi.org/10.5281/zenodo.25677267`
  - **Latest `v3.2.1` (Dec 30, 2026 — resolved Git LFS files):** `https://doi.org/10.5281/zenodo.25780007`
  - **Previous `v3.2.0` (Dec 28, 2026):** `https://doi.org/10.5281/zenodo.25705182`
  - **Previous `v3.1.0` (Dec 27, 2026):** `https://doi.org/10.5281/zenodo.25677268`
- **Please credit both upstream sources when citing this work:**

```bibtex
@dataset{indian_legal_knowledge_base_2026,
  author       = {Bugatha, Ganasyam Mani Sankar},
  title        = {Indian Legal Knowledge Base: Structured JSON Corpus of Indian Acts and Codes},
  year         = {2026},
  publisher    = {Zenodo / Hugging Face},
  version      = {v3.2.1},
  doi          = {10.5281/zenodo.25780007},
  url          = {https://doi.org/10.5281/zenodo.25677267},
  note         = {Maintained independently by GSMS-B. Concept DOI (always latest): 10.5281/zenodo.25677267. Previous versions: v3.2.0 (10.5281/zenodo.25705182), v3.1.0 (10.5281/zenodo.25677268). Hugging Face: https://huggingface.co/datasets/GSMS-B/indian-legal-knowledge-base-json}
}

@dataset{parashar_2021_annotated_central_acts,
  author       = {Parashar, Sakshi},
  title        = {An annotated dataset of Central Acts enacted by the Indian Parliament for legal research},
  year         = {2021},
  publisher    = {Zenodo},
  version      = {v1},
  doi          = {10.5281/zenodo.5088102},
  url          = {https://doi.org/10.5281/zenodo.5088102}
}

@dataset{indian_legal_central_acts_corpus_2026,
  author       = {Bugatha, Ganasyam Mani Sankar},
  title        = {Indian Legal: Central Acts Corpus (1838–2026)},
  year         = {2026},
  publisher    = {Zenodo},
  version      = {v2.3.3},
  license      = {CC-BY-4.0},
  doi          = {10.5281/zenodo.25781127},
  url          = {https://doi.org/10.5281/zenodo.25781126},
  note         = {Maintained independently by GSMS-B. Concept DOI (always latest): 10.5281/zenodo.25781126. Built from India Code, Indian Legal Knowledge Base (v3.2.1, DOI: 10.5281/zenodo.25780007), and Parashar (2021) Zenodo DOI: 10.5281/zenodo.5088102. Companion Python package: https://pypi.org/project/indian-legal/}
}
```

> **Related Paper (Upstream Dataset):** Parashar, S. et al. (2023). *CASRank: A ranking algorithm for legal statute retrieval*. DOI: [`10.1007/s11042-023-15464-0`](https://doi.org/10.1007/s11042-023-15464-0).

<div align="center">
  <sub>Independently curated and maintained by <b>Ganasyam Mani Sankar Bugatha (<a href="https://github.com/GSMS-B">GSMS-B</a>)</b> · Not legal advice.</sub>
</div>

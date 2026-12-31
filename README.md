[![MIT License](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)
[![CC-BY 4.0](https://img.shields.io/badge/Data-CC--BY_4.0-lightgrey.svg)](LICENSE-data)
![Last Updated](https://img.shields.io/badge/updated-2026--12--30-success)

# orgschema-lab-papers

Public mirror for methods notes from the practice of Orgschema Lab, by Dmitry Zharnikov (ORCID [0009-0000-6893-9231](https://orcid.org/0009-0000-6893-9231)).

Orgschema Lab applies Organizational Schema Theory in practice. The notes here are about the methods that practice uses: how to read an operational figure, what a reading can and cannot show, and what the published literature already says about it. **They are notes on methods, not evidence for the theory.** Each note states its own limits, runs from published programs, and names the published source of every result it repeats.

## Papers

### [before-after-readings/](before-after-readings/) — 2026br

**Three Readings of One Weekly Figure Before and After a Change: A Note on False Claims**

- DOI: [10.5281/zenodo.25778376](https://doi.org/10.5281/zenodo.25778376)
- Data of record and result tables: [10.57967/hf/12965](https://doi.org/10.57967/hf/12965) (dataset `spectralbranding/before-after-readings` on Hugging Face)
- Licence: CC BY 4.0 (paper and tables) + MIT (code)

A manager who changes a process and compares a weekly figure before and after meets three readings: the sign of two averages, a control chart read as a verdict, and a two-line rule from single-case research. The note sets them side by side on simulated and public weekly series, names the published source of each column, and adds four rows declared before they were run. It shows by a counting argument that four weeks after the worst month of a record look better than the four before whatever the series. Further rows, declared in this repository before they were run, add other charts, regression, a reading repeated every week and a start chosen from the past alone. One of them sets the readings to equal false-claim rates and does not favour the two-line rule, which the author uses; outside that row no reading is ranked above another. The note claims no novelty beyond an open-source search.

The text here was revised on 31 December 2026. The rows declared on 30 December are folded in (Tables 9 to 17), and three cells of Table 5 are corrected (two-line rule, city set: 5.1, 8.5 and 13.3 for 4.4, 7.8 and 12.6): for one series the start after the worst month depended on the version of Python, and it no longer does. No other rate of Tables 2 to 8 changed. The Zenodo record carries the text of 30 December until its files are next changed, and the dataset holds the first result files until its next snapshot.

The rows declared on 30 December 2026 ([`DECLARATION_2026-12-30.md`](before-after-readings/DECLARATION_2026-12-30.md)) are reported in [`RESULTS_DECLARATION_2026-12-30.md`](before-after-readings/RESULTS_DECLARATION_2026-12-30.md). Six of the eight rows were run on 31 December 2026; rows B1 and B6 wait for the file host of their data set, which did not answer. Section 7 of the results file gives the rows B7 and B8 as first reported beside the same rows on the corrected starts, and three corrections of wording.

## Related programmes

The theory this practice applies is mirrored separately at [orgschema-papers](https://github.com/spectralbranding/orgschema-papers). The other lines of the same corpus are at [sbt-papers](https://github.com/spectralbranding/sbt-papers), [meaningfulness-papers](https://github.com/spectralbranding/meaningfulness-papers) and [philosophy-papers](https://github.com/spectralbranding/philosophy-papers). The format of each paper's machine-readable bundle is [paper-spec](https://github.com/spectralbranding/paper-spec).

---

## 1 | Getting Started

```bash
git clone https://github.com/spectralbranding/orgschema-lab-papers.git
cd orgschema-lab-papers
```

The programs need `python3` (3.10 or later). The project anchor is `pyproject.toml` at the repository root; each paper's programs resolve their paths from their own folder.

## 2 | Project Layout

```
.
├── <paper-slug>/           # One directory per paper
│   ├── paper.md            # The paper
│   ├── SPINE.yaml          # Propositions, evidence, dependency graph
│   ├── ONTOLOGY.yaml       # Terms this paper owns
│   ├── paper.yaml          # Machine-readable projection of the spine
│   ├── AGENTS.md           # File-by-file guide for human or AI readers
│   ├── code/               # The programs, with their own README
│   ├── DATA_MANIFEST.yaml  # Where each data artifact lives, and why
│   ├── data/               # Where reproduce.sh puts the data it downloads; nothing is kept here
│   ├── output/tables/      # The result files the paper's tables are written from
│   └── reproduce.sh        # Runs every program of the paper
├── output/{figures,tables,logs}/
├── reproduce.sh            # Runs every paper's reproduce.sh
└── pyproject.toml
```

## 3 | Quick Start

Reproduce every paper:

```bash
./reproduce.sh
```

Or a single one:

```bash
cd before-after-readings && ./reproduce.sh
```

## 4 | Dependencies

Python 3.9 or later. The study programs use the standard library only, and their result files are the same under Python 3.9.6 and 3.14.9. One second program, which checks the first with other code, needs `numpy` (1.26 or later); with [`uv`](https://docs.astral.sh/uv/) installed it is fetched for that run, otherwise any Python with numpy will do. The rows of the second declaration (`./reproduce.sh --declared`) need numpy, and one of their programs scipy; `uv` fetches both. `curl` and `unzip` are used to download the data files, whose checksums are then compared.

## 5 | Script Map

| Script | Purpose |
|---|---|
| `reproduce.sh` | Repository orchestrator; runs every paper's own `reproduce.sh` in turn |
| `before-after-readings/reproduce.sh` | Runs the four programs below on the fixed data extract (about five minutes) |
| `before-after-readings/reproduce.sh --declared` | Runs the programs of the second declaration (about fifteen minutes); they are listed in `before-after-readings/code/README.md` |
| `before-after-readings/code/study.py` | Every reading on every series, with nothing changed and with a step: `rates.csv`, `plan_found.csv` |
| `before-after-readings/code/added.py` | The rows declared before the rerun: `added_d1.csv`, `added_r1.csv`, `added_r2.csv`, `added_r4.csv` |
| `before-after-readings/code/planning.py` | The smallest change the rule finds, by weeks before and after: `planning.csv` |
| `before-after-readings/code/check.py` | A second program written apart, for the main simulated figures |
| `before-after-readings/code/emit_tables.py` | Writes the paper's tables 2 to 17 from the result files |

## 6 | Citation

See [CITATION.cff](CITATION.cff), or the per-paper `CITATION.cff` in each directory. Cite the individual paper and not this repository, by its concept DOI once it has one.

## 7 | Licence

Code is MIT ([LICENSE](LICENSE)). Papers and tables are CC BY 4.0 ([LICENSE-data](LICENSE-data)). Third-party data keeps its own terms, named in each paper's `DATA_MANIFEST.yaml`.

## Data Availability

Data follows one rule: **one canonical home per artifact, chosen by type and not by size.**

- **Primary data of record**, which cannot be regenerated (here, a fixed extract of a public source that is updated daily), lives in a citable Hugging Face dataset named in the paper's `DATA_MANIFEST.yaml`, and is not kept in this repository. `reproduce.sh` downloads it and compares its checksum.
- **Result tables** are regenerated by the committed, seeded programs. A copy is kept in each paper's `output/tables/` and in the dataset, so that the paper's tables have a fixed copy to be compared with a rerun.
- **Third-party data with its own DOI** is downloaded from its source by `reproduce.sh` and is not redistributed.

---

*Last updated: 2026-12-30*

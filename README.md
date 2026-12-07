# Is Cantonese the best key to Sino-Korean, Sino-Japanese and Sino-Vietnamese readings? A held-out test of 39 Chinese varieties

Code for the paper in `paper/draft.md`. Every number in the paper comes from `RESULTS.md`, which `code/make_report.py` writes. Do not edit `RESULTS.md` by hand.

**Links**
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.24924509
- Archived release (Zenodo): https://doi.org/10.5281/zenodo.24923222
- Author: Peter Pang, Independent Researcher, Hong Kong, ORCID [0009-0006-5503-0604](https://orcid.org/0009-0006-5503-0604)

## Data (download into `data/`; not redistributed here)

| folder | source | licence | used for |
|---|---|---|---|
| `data/beidazihui/` | github.com/lexibank/beidazihui (`raw/characters.tsv`, `raw/wordlist.tsv`, `raw/doc_edit.xml`) | CC BY 4.0 | 18 Hanyu Fangyin Zihui dialects and the Middle Chinese class labels |
| `data/maigo/mcpdict.zip` | github.com/MaigoAkisame/MCPDict (`assets/databases/mcpdict.zip`) | MIT repository; readings from published dictionaries | Sino-Korean, Go-on, Kan-on, Sino-Vietnamese targets |
| `data/osfans/x/assets/databases/mcpdict.db` | github.com/osfans/MCPDict release APK (zip; only the sqlite database is read) | MIT code; dialect tables of mixed copyright | the 21 extra varieties, the same-city check and the wide sweep |
| `data/tshet/` | github.com/nk2028/tshet-uinh-data | CC0 | cross-check of Middle Chinese positions |
| `data/unihan/` | Unicode Unihan database (`Unihan_DictionaryLikeData.txt`, `Unihan_Variants.txt`, `Unihan_Readings.txt`) | Unicode licence | phonetic families (kPhonetic), simplified→traditional mapping |

The reading tables are used for analysis only. This repository releases scores and correspondence rules, never the tables.

## Rerun everything

```powershell
./run_all.ps1
```

This takes about 1.5 hours on 4 threads. The steps:
1. `code/build_data.py` builds three panels: `zihui` (main), `wide` and `check`. Output goes to `work/readings_*.pkl`.
2. `code/analysis.py <panel>` evaluates lookup rules and logistic regression under phonetic-family holdout. It also computes the chance-corrected information, pairs, the Middle Chinese decomposition, codas and robustness. Output goes to `work/results_<panel>.json`.
3. `code/mc_control.py <panel>` runs the shuffled-variety calibration for gain over the Middle Chinese label. Output goes to `work/control_<panel>.json`.
4. `code/seeds.py <panel>` scores lookup under five fold assignments. Output goes to `work/seeds_<panel>.json`.
5. `code/make_report.py` writes `RESULTS.md` (supplementary Tables S1–S12) and `paper/fig*.png`.
6. `code/export_rules.py` and `code/appendix_a.py` write the appendices and `paper/supplement_rules.md`.
7. `code/assemble.py` builds `paper/draft.md` from the section files `paper/draft_*.md`.
8. `code/build_pdf.py` builds `paper/Pang_sino_xenic_preprint_v1.0.pdf` from `paper/draft.md` with headless Edge.

`code/sweep.py` (every MCPDict table) is optional and not used in the paper.

Run Python as `python -I -X utf8`. The code is in `code/`:
- `sxcore.py` holds the methods, which work on any reading table;
- `parse.py` handles notation;
- `mcp_load.py` reads MCPDict.

## About this release folder
- `results/` holds copies of the derived outputs the scripts write to `work/` (scores, counts and rules only).
- The source reading tables are not included. Download them from the sources in Appendix A, then run `./run_all.ps1`.
- Code: MIT (`LICENSE`). Results, text and figures: CC BY 4.0.

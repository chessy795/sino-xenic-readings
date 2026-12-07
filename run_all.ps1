# Rerun the whole Sino-Xenic study from the downloaded data (data/ must already hold the sources listed in README.md).
# One heavy job at a time, at most 4 threads. About 1.5 hours in all.
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$env:OMP_NUM_THREADS = '1'; $env:OPENBLAS_NUM_THREADS = '1'; $env:MKL_NUM_THREADS = '1'
python -I -X utf8 code/build_data.py
python -I -X utf8 code/analysis.py check
python -I -X utf8 code/analysis.py zihui
python -I -X utf8 code/analysis.py wide
python -I -X utf8 code/mc_control.py zihui
python -I -X utf8 code/mc_control.py wide
python -I -X utf8 code/seeds.py zihui
python -I -X utf8 code/seeds.py wide
python -I -X utf8 code/make_report.py
python -I -X utf8 code/export_rules.py
python -I -X utf8 code/appendix_a.py
python -I -X utf8 code/assemble.py
python -I -X utf8 code/build_pdf.py
# optional, not used in the paper: python -I -X utf8 code/sweep.py

#!/usr/bin/env bash
#
# Reproduce every computed number in "Three Readings of One Weekly Figure Before and After a Change".
#
#   ./reproduce.sh              run everything on the fixed city extract (about five minutes);
#                               the extract is downloaded from its dataset record and its checksum compared
#   ./reproduce.sh --fresh      download the city file anew first; it is live, so figures for the
#                               city set may then differ a little from the paper
#   ./reproduce.sh --declared   run the rows of the second declaration (DECLARATION_2026-12-30.md) in
#                               place of the paper's tables; about fifteen minutes; needs uv
#   DATA=/some/folder ./reproduce.sh     keep the downloaded files somewhere else
#   PYTHON="uv run --no-project python" ./reproduce.sh     use another interpreter than python3
#
# Needs python3 (3.9 or later; standard library only) and, for check.py, uv or any Python with numpy.
# The result files of the paper's tables are the same, byte for byte, under Python 3.9.6 and 3.14.9
# (checked on 31 December 2026). The rows of the second declaration need numpy, and one of their
# programs scipy; uv fetches both. Rows B1 and B6 of that declaration have no program: the host of
# their data set did not answer, and nothing is downloaded for them here.
# The sales set (UCI 396, CC BY 4.0, doi:10.24432/C5XS4Q) is downloaded once and its checksum compared.
# All seeds are fixed in the code. Output: output/tables/*.csv and output/logs/*.log.

set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CODE="$HERE/code"
DATA="${DATA:-$HERE/data}"
TABLES="$HERE/output/tables"
LOGS="$HERE/output/logs"
SALES_MD5="8b2fbb5c7afb2ce52474383d2124c03d"
EXTRACT_MD5="7ce8cd538f5edc971cffe2f5ef3e3c78"
EXTRACT_URL="https://huggingface.co/datasets/spectralbranding/before-after-readings/resolve/main/nyc_weekly.csv"
FRESH_RUN=0
DECLARED=0
read -r -a PY <<< "${PYTHON:-python3}"
mkdir -p "$DATA" "$TABLES" "$LOGS"

md5_of() { if command -v md5sum >/dev/null 2>&1; then md5sum "$1" | cut -d' ' -f1; else md5 -q "$1"; fi; }

if [[ "${1:-}" == "--declared" ]]; then
    DECLARED=1
fi
if [[ "${1:-}" == "--fresh" ]]; then
    FRESH_RUN=1
    FRESH="$(mktemp -d)"
    sh "$CODE/fetch.sh" "$FRESH"
    "${PY[@]}" -I "$CODE/extract.py" "$FRESH" "$DATA"
    cp "$FRESH/Sales_Transactions_Dataset_Weekly.csv" "$DATA/"
fi

if [[ ! -f "$DATA/nyc_weekly.csv" ]]; then
    curl -fsSL -m 120 -o "$DATA/nyc_weekly.csv" "$EXTRACT_URL"
fi
if [[ "$FRESH_RUN" == 0 && "$(md5_of "$DATA/nyc_weekly.csv")" != "$EXTRACT_MD5" ]]; then
    echo "the city extract does not have the checksum the paper was run on" >&2
    exit 1
fi
if [[ ! -f "$DATA/Sales_Transactions_Dataset_Weekly.csv" ]]; then
    curl -fsS -m 120 -o "$DATA/sales.zip" https://archive.ics.uci.edu/static/public/396/sales+transactions+dataset+weekly.zip
    unzip -oq "$DATA/sales.zip" -d "$DATA"
fi
if [[ "$(md5_of "$DATA/Sales_Transactions_Dataset_Weekly.csv")" != "$SALES_MD5" ]]; then
    echo "the sales file does not have the checksum the paper was run on" >&2
    exit 1
fi

if [[ "$DECLARED" == 1 ]]; then
    # The rows declared on 30 December 2026. past_start.py compares its reference rows with rates.csv and
    # added_r1.csv, which the run without --declared writes and which are kept in output/tables. The files
    # declared_*_as_reported.csv and declared_*_first_run.csv are earlier outputs of past_start.py, kept
    # as records; no program writes them now (RESULTS_DECLARATION_2026-12-30.md, sections 3 and 7).
    NP=(uv run --no-project --with numpy python)
    "${NP[@]}" "$CODE/run_lengths.py" "$TABLES" | tee "$LOGS/run_lengths.log"
    "${PY[@]}" -I "$CODE/repeated.py" "$DATA" "$TABLES" | tee "$LOGS/repeated.log"
    "${NP[@]}" "$CODE/other_readings.py" "$DATA" "$TABLES" | tee "$LOGS/other_readings.log"
    "${NP[@]}" "$CODE/past_start.py" "$DATA" "$TABLES" | tee "$LOGS/past_start.log"
    uv run --no-project --with numpy --with scipy python "$CODE/check_declared.py" "$TABLES" | tee "$LOGS/check_declared.log"
    "${PY[@]}" -I "$CODE/compare_programs.py" "$TABLES" | tee "$LOGS/compare_programs.log"
    echo "done: $TABLES"
    exit 0
fi

"${PY[@]}" -I "$CODE/study.py" "$DATA" "$TABLES" | tee "$LOGS/study.log"
"${PY[@]}" -I "$CODE/added.py" "$DATA" "$TABLES" | tee "$LOGS/added.log"
"${PY[@]}" -I "$CODE/planning.py" "$TABLES" | tee "$LOGS/planning.log"
if command -v uv >/dev/null 2>&1; then
    uv run --no-project --with numpy python "$CODE/check.py" | tee "$LOGS/check.log"
else
    python3 "$CODE/check.py" | tee "$LOGS/check.log"
fi
echo "done: $TABLES"

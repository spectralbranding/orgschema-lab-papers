#!/usr/bin/env bash
#
# Reproduce every computed number in "Three Readings of One Weekly Figure Before and After a Change".
#
#   ./reproduce.sh              run everything on the fixed city extract in data/ (about five minutes)
#   ./reproduce.sh --fresh      download the city file anew first; it is live, so figures for the
#                               city set may then differ a little from the paper
#   DATA=/some/folder ./reproduce.sh     keep the downloaded files somewhere else
#
# Needs python3 (3.10 or later; standard library only) and, for check.py, uv or any Python with numpy.
# The sales set (UCI 396, CC BY 4.0, doi:10.24432/C5XS4Q) is downloaded once and its checksum compared.
# All seeds are fixed in the code. Output: output/tables/*.csv and output/logs/*.log.

set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CODE="$HERE/code"
DATA="${DATA:-$HERE/data}"
TABLES="$HERE/output/tables"
LOGS="$HERE/output/logs"
SALES_MD5="8b2fbb5c7afb2ce52474383d2124c03d"
mkdir -p "$DATA" "$TABLES" "$LOGS"

md5_of() { if command -v md5sum >/dev/null 2>&1; then md5sum "$1" | cut -d' ' -f1; else md5 -q "$1"; fi; }

if [[ "${1:-}" == "--fresh" ]]; then
    FRESH="$(mktemp -d)"
    sh "$CODE/fetch.sh" "$FRESH"
    python3 -I "$CODE/extract.py" "$FRESH" "$DATA"
    cp "$FRESH/Sales_Transactions_Dataset_Weekly.csv" "$DATA/"
fi

if [[ ! -f "$DATA/nyc_weekly.csv" ]]; then
    cp "$HERE/data/nyc_weekly.csv" "$DATA/"
fi
if [[ ! -f "$DATA/Sales_Transactions_Dataset_Weekly.csv" ]]; then
    curl -fsS -m 120 -o "$DATA/sales.zip" https://archive.ics.uci.edu/static/public/396/sales+transactions+dataset+weekly.zip
    unzip -oq "$DATA/sales.zip" -d "$DATA"
fi
if [[ "$(md5_of "$DATA/Sales_Transactions_Dataset_Weekly.csv")" != "$SALES_MD5" ]]; then
    echo "the sales file does not have the checksum the paper was run on" >&2
    exit 1
fi

python3 -I "$CODE/study.py" "$DATA" "$TABLES" | tee "$LOGS/study.log"
python3 -I "$CODE/added.py" "$DATA" "$TABLES" | tee "$LOGS/added.log"
python3 -I "$CODE/planning.py" "$TABLES" | tee "$LOGS/planning.log"
if command -v uv >/dev/null 2>&1; then
    uv run --no-project --with numpy python "$CODE/check.py" | tee "$LOGS/check.log"
else
    python3 "$CODE/check.py" | tee "$LOGS/check.log"
fi
echo "done: $TABLES"

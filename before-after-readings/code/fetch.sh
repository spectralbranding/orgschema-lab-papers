#!/bin/sh
# Download the two public sets the study reads into the folder given: ./fetch.sh FOLDER
# Companion code of Zharnikov (2026br); MIT licence.
set -eu
cd "$1"
# New York City service requests (NYC Open Data, erm2-nwe9): by day of the request and type, how many came and how many
# were closed within 7 days. The file is live: closing dates can be corrected later, so a new download may differ a little.
for span in 2023-01-02:2023-07-01 2023-07-01:2024-01-01 2024-01-01:2024-07-01 2024-07-01:2024-12-30; do
  from=${span%%:*}; to=${span##*:}
  curl -fsSG -m 280 https://data.cityofnewyork.us/resource/erm2-nwe9.csv -o "nyc_$from.csv" \
    --data-urlencode '$select=date_trunc_ymd(created_date) as d,complaint_type,count(*) as n,sum(case(date_diff_d(closed_date,created_date)<=7,1,true,0)) as k' \
    --data-urlencode "\$where=created_date >= '$from' and created_date < '$to'" \
    --data-urlencode '$group=d,complaint_type' --data-urlencode '$order=d,complaint_type' --data-urlencode '$limit=200000'
done
# Weekly sales of 811 products over 52 weeks (UCI Machine Learning Repository, set 396).
curl -fsS -m 120 -o sales.zip https://archive.ics.uci.edu/static/public/396/sales+transactions+dataset+weekly.zip
unzip -oq sales.zip

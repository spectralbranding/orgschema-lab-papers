# Data

`nyc_weekly.csv` is not kept in this repository. Its home is the dataset record of the paper,
<https://huggingface.co/datasets/spectralbranding/before-after-readings>, from which `reproduce.sh` downloads it and
compares its checksum (md5 `7ce8cd538f5edc971cffe2f5ef3e3c78`). It is the fixed extract the paper's figures for the city set were run on: for every
type of service request and each of the 104 weeks from 2023-01-02, the number of requests created
(`n`) and the number of those closed within 7 days (`k`). It was built on 2026-12-29 by
`code/fetch.sh` and `code/extract.py` from NYC Open Data, *311 Service Requests from 2010 to
Present* (set `erm2-nwe9`, https://data.cityofnewyork.us/d/erm2-nwe9). The city's file is live and
closing dates can be corrected later, which is why the extract is kept as a dataset.

The sales set is not kept here. `reproduce.sh` downloads it and compares its checksum:
Tan, James (2014), *Sales Transactions Weekly*, UCI Machine Learning Repository,
https://doi.org/10.24432/C5XS4Q, CC BY 4.0; file `Sales_Transactions_Dataset_Weekly.csv`,
md5 `8b2fbb5c7afb2ce52474383d2124c03d`.

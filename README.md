# ops-data-audit

Python script that flags spreadsheet/ERP data exceptions (duplicates, missing fields, unit mismatches) before reporting or planning.

![ERP Data Audit: Exceptions Flagged by Type](chart.png)

## Why It Matters
Catching bad rows early prevents false stockouts, missed ship dates, and rework. This sample run flagged 7 exceptions for review.

## Run It
```bash
pip install -r requirements.txt
python build.py

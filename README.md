# Cashflow Profiler

Profile inflows and outflows by period and surface unusual concentration of funds.

Part of the **Financial Forensics Suite** by S M Nazmuz Sakib: 20 offline, auditable analytical tools for banking and finance.

![Cashflow Profiler cover](docs/cover.png)

## Scope, ethics and responsible use

This tool analyses financial data **you are authorised to process**. It runs
entirely offline, makes no network calls, and never uploads records.

- Use it for defensive investigation, internal audit and education only.
- Statistical flags are leads for a qualified human investigator, never proof
  of fraud, and never an automated basis for denying a customer service.
- Validate every model and threshold on your own data and document false
  positives before using results operationally.
- Respect applicable privacy, banking-secrecy and AML regulations.

## Windows executable

Download `finforensic-cashflow-profiler.exe` from this repository's [Releases](../../releases) page, or build it yourself with PyInstaller. No Python installation is required to run the EXE.

```powershell
.\finforensic-cashflow-profiler.exe --input transactions.csv --output report.json
```

![Demo](docs/demo.mp4)

## Run from source

```bash
pip install -e ".[test]"
python cli.py --input transactions.csv --output report.json
pytest -q
```

finforensic-cashflow-profiler.exe --input transactions.csv --output cashflow.json

## Detailed use cases

1. Build a monthly cash-flow picture from a raw transaction export.
2. Spot months where nearly all activity is one-directional.
3. Compare seasonal inflows across branches or business units.
4. Feed the profile into a larger forensic report.

## Input format

A CSV file with columns appropriate to the analysis, or a JSON list of objects. The tool writes a JSON report with a `summary` field.

## Copyright

Copyright (c) 2026 S M Nazmuz Sakib. All rights reserved.
Contact: 48468223+Sakibpedia@users.noreply.github.com
Licensed under the MIT License — see [LICENSE](LICENSE).

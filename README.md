# support-triage-kit

Practical templates, triage rules, and a short Python script for keeping a first-level (L1) customer support queue organized when real portal or app bugs show up next to everyday account questions.

## Why I built this

In digital portal and subscription support teams, the same friction keeps showing up:

- Standard tickets (expired password links, first-month pro-rata invoices, IBAN updates) land in the same queue as broken app releases or `500` errors on PDF downloads.
- Different agents write slightly different replies in German and English, or make vague promises on bug-fix timelines.
- Forwarding a raw 10-message email chain to developers slows everyone down when they really just need the app version, affected ticket count, HTTP status, and three steps to reproduce.

This repo keeps those everyday support docs in one place alongside a small standard-library Python script (`summary.py`) to check weekly queue numbers from a CSV export.

## Sample output

![Weekly ticket summary output](docs/output.png)

## Files

```text
.
├── triage/
│   └── priority-matrix.md          # P1-P4 definitions, L1 vs. Engineering checklist
├── templates/
│   ├── reply-templates-de-en.md    # German & English replies for 4 common ticket types
│   └── bug-handoff-template.md     # One-page bug report format for developers
├── examples/
│   └── sample-bug-reports.md       # 3 filled-out portal/app bug escalations
├── data/
│   └── weekly_tickets.csv          # Anonymized 30-ticket weekly queue sample
├── summary.py                      # Standard-library weekly KPI summary script
└── tests/
    └── test_summary.py             # Unit tests for CSV loading and KPI math
```

## Running the weekly ticket summary

`summary.py` uses only Python's standard library (`csv`, `sys`, `collections.Counter`), so no packages or virtual environment are needed.

```bash
python3 summary.py data/weekly_tickets.csv
```

## Running tests

```bash
python3 -m unittest discover -s tests
```

## License

[MIT](LICENSE)

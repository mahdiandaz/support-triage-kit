# support-triage-kit

Practical templates, triage rules, and a small Python script for keeping first-level (L1) customer support queues structured when portal or mobile app bugs mix with everyday account questions.

## Why this exists

In many digital subscription, leasing, and self-service portal teams, three avoidable bottlenecks slow down both support and engineering:

1. **Routine requests bury real outages:** Standard tickets (expired password links, first-month pro-rata invoice questions, IBAN updates) land in the same inbox as broken app releases or `500` errors on invoice downloads.
2. **Inconsistent customer replies:** Different agents write slightly different explanations in German and English, or make vague timeline promises on bug fixes and feature requests.
3. **Unstructured developer handoffs:** Forwarding a raw 10-message customer email thread to Engineering wastes time when all a developer needs is the affected version, affected ticket count, HTTP error, and three steps to reproduce.

This repository puts those day-to-day support building blocks in one place, alongside a short standard-library Python script (`summary.py`) to review weekly queue numbers from a CSV export.

## Repository layout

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

`summary.py` uses only Python's standard library (`csv`, `sys`, `collections.Counter`) — no external packages or virtual environment required. Pass any CSV file matching the columns in `data/weekly_tickets.csv`:

```bash
python3 summary.py data/weekly_tickets.csv
```

Output on the included sample week:

```text
Weekly Support Ticket Summary
-----------------------------
Total tickets:         30
L1 resolution rate:    76.7% (23/30)
Avg first response:    39.9 min
Escalated to dev:      6

Top ticket categories:
  - login_2fa          9
  - invoice_billing    8
  - account_iban       6
  - contract_status    4
  - feature_feedback   3
```

## Running tests

```bash
python3 -m unittest discover -s tests
```

## License

[MIT](LICENSE)

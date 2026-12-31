# Bug Handoff Template (Support -> Engineering)

Use this format when escalating a reproducible bug or multi-customer incident from support to Engineering. Keep descriptions factual and short so developers can reproduce the problem without reading the full customer thread.

---

```markdown
## [BUG-XXX] [Area] Short description of what fails

- **Priority:** P1 / P2 / P3 / P4
- **Reported volume:** X tickets since YYYY-MM-DD HH:MM CET
- **Sample support tickets:** TCK-XXXX, TCK-YYYY
- **Affected environment:** Web portal / iOS app / Android app (version, OS, browser)
- **Account / reference:** Test account or anonymized customer ID + timestamp (CET/UTC)

### Steps to Reproduce
1. ...
2. ...
3. ...

### Expected Behavior
What should happen from the user's perspective.

### Actual Behavior
Exact UI error message, broken state, and HTTP status / endpoint if visible in browser DevTools.

### Current Workaround for L1
What support is currently telling or sending affected customers (or "None available").
```

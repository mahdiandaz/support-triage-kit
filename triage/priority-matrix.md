# Priority Matrix & Escalation Guide

This guide defines how incoming customer tickets are prioritized in first-level support (L1) and when an issue should be handed off to Engineering or DevOps.

**Rule of thumb:** If you are unsure whether an issue is P1 or P2, treat it as P1 until you confirm how many users are affected or whether a workaround exists. Check recent release notes and open bug tickets before creating a new escalation.

## Priority Levels (P1–P4)

| Priority | Impact & Scope | Typical Examples | First Response Target | Default Action |
| :--- | :--- | :--- | :--- | :--- |
| **P1 — Critical** | Core portal or mobile app unusable for all or a large share of customers; payment, checkout, or login blocked; potential customer data exposure. | Login or 2FA broken after app update; checkout returning `500` errors; customer sees another user's contract data. | Within 15 min | Ping on-call / Engineering channel immediately, open a bug handoff, update status note for L1 queue. |
| **P2 — High** | Important feature broken for a specific group of users with no self-service workaround, but core login/usage still works. | PDF invoice download failing for renewed contracts; employer admin export timing out; SEPA mandate submission failing on one browser. | Within 1 hour | Reproduce on test account, file bug handoff (`templates/bug-handoff-template.md`), apply manual backoffice workaround if available. |
| **P3 — Medium** | Single-account issue, minor bug with a simple workaround, or standard operational request. | IBAN field rejecting spaces; password reset link expired; billing or pro-rata invoice question; address update. | Within 4 business hours | Resolve directly in L1 if administrative. If caused by a UI/validation bug, give customer the workaround and log a P3 bug ticket. |
| **P4 — Low** | Cosmetic UI issue, general inquiry, or feature suggestion that does not block normal usage. | Dark mode request; typo on settings page; question about contract end date months ahead. | Within 1 business day | Reply in L1 using standard template; tag ticket category for the weekly summary. Do not escalate to DevOps. |

## When L1 Resolves Directly

Keep the ticket in L1 and do **not** open a developer ticket when:

- **Account state explains the behavior:** The user's reset link expired after 30 minutes, the account was temporarily locked after failed login attempts, or an old email address is on file.
- **Admin backoffice tools cover the fix:** Manual IBAN/address change, resending an invoice PDF, or resetting a 2FA device after identity verification.
- **The bug is already known and tracked:** Link the customer ticket to the existing `[BUG-ID]`, send the acknowledged-bug reply template (including any workaround), and increment the affected ticket count on the existing bug report instead of creating a duplicate.
- **Billing or contract questions:** Explain the calculation (for example pro-rata charges in the first month) or forward purely accounting-related adjustments to Finance/Backoffice rather than Engineering.

## Checklist Before Escalating to Engineering

Before handing a ticket to developers, spend three minutes checking these five points:

1. **Check recent deployments and open bugs:** Did a web or mobile release go out today? Is another agent already tracking the same symptom?
2. **Rule out local browser/session issues:** Ask or test whether the error happens in a private window or another browser, unless multiple customers already reported the exact same error within a short window.
3. **Reproduce or capture concrete evidence:** Try the steps on a test account. If the bug depends on specific customer contract data and cannot be reproduced on a test user, record the exact timestamp (with timezone), anonymized account ID, URL/screen, and exact error text.
4. **Count related tickets:** Search the queue for the last 24–48 hours. "7 tickets since 09:30" helps developers judge urgency much faster than a single forwarded email.
5. **Use the handoff format:** Summarize the issue using [`templates/bug-handoff-template.md`](../templates/bug-handoff-template.md). Never paste an unedited 10-message customer email thread as a bug description.

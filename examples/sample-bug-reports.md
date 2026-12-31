# Sample Bug Handoffs

Three anonymized examples showing how customer tickets from the weekly queue (`data/weekly_tickets.csv`) are turned into structured developer bug reports.

---

## [BUG-418] [Auth / Mobile] iOS app v2.14.0 rejects valid 6-digit SMS 2FA codes when pasted via autofill

- **Priority:** P1
- **Reported volume:** 4 tickets since 2026-03-18 08:40 CET (started shortly after iOS v2.14.0 rollout)
- **Sample support tickets:** `TCK-1012`, `TCK-1013`, `TCK-1015`, `TCK-1016`
- **Affected environment:** iOS App v2.14.0 on iOS 18.2 / 18.3 (iPhone 14, iPhone 15). Web login on mobile Safari is unaffected.
- **Account / reference:** Reproduced on staging test account `usr_test_04` at `2026-03-18 09:05 CET`

### Steps to Reproduce
1. Open the iOS app (v2.14.0) and sign in with email and password on an account with SMS 2FA enabled.
2. Wait for the 6-digit SMS code to arrive.
3. Tap the iOS keyboard one-time-code autofill suggestion above the keypad.

### Expected Behavior
The 6 digits populate the input field and verify the session, logging the user into the dashboard.

### Actual Behavior
The form submits immediately on autofill and displays `"Der eingegebene Sicherheitscode ist ungültig"` (`400 Bad Request` on `POST /api/v1/auth/verify-otp`). Inspecting the staging payload shows a trailing space character (`"482910 "`) sent when iOS autofill populates the single text field.

### Current Workaround for L1
Ask affected iOS users to type the 6 digits manually on the keypad instead of tapping the autofill banner, or sign in via mobile browser until the hotfix is live. (`TCK-1016` was resolved directly in L1 with this workaround.)

---

## [BUG-412] [Billing Portal] PDF invoice download returns HTTP 500 for contracts renewed after 2026-03-01

- **Priority:** P2
- **Reported volume:** 3 tickets between 2026-03-16 and 2026-03-20
- **Sample support tickets:** `TCK-1004`, `TCK-1009`, `TCK-1026`
- **Affected environment:** Customer Web Portal (reproduced on Chrome 134 / Windows 11 and Safari 18 / macOS)
- **Account / reference:** Customer ref `cust_88412` (`2026-03-16 10:14 CET`) and `cust_90107` (`2026-03-17 14:22 CET`)

### Steps to Reproduce
1. Log in as a customer whose contract was renewed into a second term after `2026-03-01`.
2. Navigate to **Rechnungen** (`/portal/invoices`).
3. Click **PDF herunterladen** on the March 2026 invoice.

### Expected Behavior
The browser downloads `Rechnung_2026-03_<contract_id>.pdf`.

### Actual Behavior
The loading spinner runs for ~3 seconds and shows `"Dokument konnte nicht geladen werden. Bitte versuchen Sie es später erneut."` Browser DevTools network tab shows `GET /api/v2/invoices/inv_202603_88412/pdf` returning `500 Internal Server Error`. Older invoices from before the contract renewal download normally on the same account.

### Current Workaround for L1
L1 agents can still generate and download the invoice PDF through the internal backoffice admin view and email it to the customer as an attachment (`TCK-1026` handled this way without opening a duplicate dev escalation).

---

## [BUG-421] [Account Settings] SEPA IBAN form rejects valid German IBANs entered with spaces

- **Priority:** P3
- **Reported volume:** 3 tickets this week (most customers figure it out on retry; 1 escalated for validation fix)
- **Sample support tickets:** `TCK-1018`
- **Affected environment:** Customer Web Portal — **Zahlungsdaten ändern** (`/portal/settings/payment`), all desktop/mobile browsers
- **Account / reference:** Reproduced on staging test account `usr_test_02` at `2026-03-18 15:10 CET`

### Steps to Reproduce
1. Go to `/portal/settings/payment` and click **IBAN aktualisieren**.
2. Paste a valid 22-character German IBAN formatted in standard 4-character blocks, e.g. `DE89 3704 0044 0532 0130 00`.
3. Click **Speichern**.

### Expected Behavior
The input field strips whitespace (or accepts grouped IBAN formatting) and saves the updated SEPA mandate.

### Actual Behavior
The input field enforces `maxlength="22"` before stripping spaces, truncating the pasted string to `DE89 3704 0044 0532 01` and showing the inline error `"Bitte geben Sie eine gültige IBAN ein."`

### Current Workaround for L1
Tell customers to paste or type the 22-character IBAN without spaces, or update the IBAN in backoffice after standard verification.

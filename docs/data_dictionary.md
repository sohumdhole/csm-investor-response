# Data Dictionary

This document details the database schema and variables used in the study: **Does Customer Success Management Pay? An Econometric Causal Analysis of CSM strategic announcements**.

---

## 1. CSM Events Dataset (`data/raw/csm_events.csv`)

| Variable Name | Storage Type | Allowed Values | Description |
| :--- | :--- | :--- | :--- |
| `event_id` | VARCHAR(36) | Pattern: `evt_\d{3}` | Unique identifier for each event. |
| `company_name` | VARCHAR(255) | Text | Official name of the corporate entity. |
| `ticker` | VARCHAR(12) | Text (Uppercase) | Public stock ticker symbol (e.g. `HUBS`, `TWLO`). |
| `exchange` | VARCHAR(50) | `NYSE`, `NASDAQ` | The exchange where the stock is primarily traded. |
| `country` | VARCHAR(50) | `USA` | Headquarters country. |
| `industry` | VARCHAR(100) | Text | GICS Classification. |
| `announcement_date`| DATE | YYYY-MM-DD | The date of the earliest public disclosure of the leadership appointment. Keep unchanged. |
| `announcement_timing`| VARCHAR(20) | `BEFORE_CLOSE`, `AFTER_CLOSE`, `UNKNOWN` | Timing of publication relative to market hours (requires cited timestamp). |
| `timing_source` | VARCHAR(255) | Text | Documented evidence or cited timestamp URL supporting timing classification. |
| `effective_event_date`| DATE | YYYY-MM-DD | Trading session used as $t=0$ (shifted to next trading day if `AFTER_CLOSE`). |
| `event_type` | VARCHAR(50) | `CCO_ANNOUNCEMENT`, `CCSO_ANNOUNCEMENT` | Category of CSM leadership announcement. |
| `announcement_text`| TEXT | Text | Verbatim quotation or descriptive sentence from the source. |
| `source_url` | VARCHAR(2048) | URL | Permanent traceable URL to the primary announcement. |
| `secondary_source_url`| VARCHAR(2048) | URL / Empty | URL to a secondary verification source (e.g., SEC Form 8-K). |
| `verification_status`| VARCHAR(20) | `VERIFIED`, `AMBIGUOUS`, `UNVERIFIED` | Status of manual audits and verification. |
| `confounding_flag` | BOOLEAN | `TRUE`, `FALSE` | Indicates whether a major confounding event occurred within $\pm 5$ trading days. |
| `confounding_notes` | TEXT | Text / Empty | Explanatory note of confounding events (e.g. quarterly earnings). |
| `date_collected` | DATE | YYYY-MM-DD | The date when this observation was manually collected and verified. |
| `csm_explicit` | BOOLEAN | `TRUE`, `FALSE` | Indicates whether the source explicitly mentions customer success. |
| `first_time_role` | VARCHAR(20) | `TRUE`, `FALSE`, `UNKNOWN` | Indicates whether the position itself is genuinely new to the firm (requires explicit text proof). |
| `first_time_evidence_quote`| TEXT | Text | Verbatim quotation proving that the role is first-ever/newly created. |
| `first_time_evidence_basis`| TEXT | Text | Audit reasoning for the first-time role coding. |
| `retention_responsibility`| BOOLEAN | `TRUE`, `FALSE` | Indicates whether the executive has direct responsibility for retention/renewals. |
| `adoption_strength`| VARCHAR(20) | `STRONG`, `MODERATE`, `WEAK` | Recalculated strength based on explicit CS, organizational novelty, and retention responsibility. |
| `evidence_quote` | TEXT | Text | Supporting quote establishing CS responsibilities. |
| `evidence_basis` | TEXT | Text | Audit notes explaining the strength coding. |

---

## 2. Event-Level Results (`results/tables/event_level_results.csv`)

| Variable Name | Storage Type | Allowed Values | Description |
| :--- | :--- | :--- | :--- |
| `event_id` | VARCHAR(36) | Pattern: `evt_\d{3}` | Unique identifier for each event. |
| `company_name` | VARCHAR(255) | Text | Official name of the corporate entity. |
| `ticker` | VARCHAR(12) | Text | Stock ticker. |
| `announcement_date`| DATE | YYYY-MM-DD | Original calendar disclosure date. |
| `announcement_timing`| VARCHAR(20) | `BEFORE_CLOSE`, `AFTER_CLOSE`, `UNKNOWN` | Timing classification. |
| `effective_event_date`| DATE | YYYY-MM-DD / `NA` | Actual trading day used as $t=0$ in returns OLS model alignment. |
| `adoption_strength`| VARCHAR(20) | `STRONG`, `MODERATE`, `WEAK` | Coded strength classification. |
| `confounding_flag` | VARCHAR(10) | `TRUE`, `FALSE` | Confounding flag. |
| `return_data_available`| VARCHAR(10) | `TRUE`, `FALSE` | Indicates whether return series was successfully downloaded from API. |
| `inclusion_status` | VARCHAR(15) | `INCLUDED`, `EXCLUDED` | Overall inclusion status of the event in OLS returns estimation. |
| `exclusion_reason` | VARCHAR(255) | Text | Explanation of exclusion (e.g. delisting or insufficient history). |
| `CAR_[-1,+1]` | VARCHAR(20) | Percentage / `NA` | Cumulative Abnormal Return over [-1, +1] window. |
| `CAR_[-3,+3]` | VARCHAR(20) | Percentage / `NA` | Cumulative Abnormal Return over [-3, +3] window. |
| `CAR_[-5,+5]` | VARCHAR(20) | Percentage / `NA` | Cumulative Abnormal Return over [-5, +5] window. |

# Provenance Ledger

This ledger tracks the primary source verification, audit logs, and verification status for the 15 verified public events in the CSM Pilot Dataset.

---

## Timing and Strength Coding System

- **Announcement Timing:** Classified as `BEFORE_CLOSE` (verified publication timestamp before market close), `AFTER_CLOSE` (after market close), or `UNKNOWN` (no cited timestamp in source).
- **First-Time Role:** Classified as `TRUE` (source explicitly says "first-ever", "first CCO", "newly created position" or similar), `FALSE` (known earlier holder), or `UNKNOWN` (source is silent).
- **Adoption Strength:**
  - `STRONG`: Explicit Customer Success responsibility plus either a genuinely first/new organizational role or explicit retention/renewal ownership.
  - `MODERATE`: Explicit Customer Success responsibility but limited evidence of organizational novelty or retention ownership.
  - `WEAK`: Generic customer experience leadership without explicit CS.

---

## Verified Adoption Events Log

### 1. HubSpot (HUBS)
*   **Event ID:** `evt_001`
*   **Adoption Date (announcement_date):** 2019-12-17
*   **Announcement Timing:** `BEFORE_CLOSE`
*   **Timing Source:** PRNewswire timestamp Dec 17, 2019, 08:00 EST (https://www.prnewswire.com/news-releases/hubspot-appoints-yamini-rangan-as-chief-customer-officer-300975878.html)
*   **Effective Event Date (t=0):** 2019-12-17
*   **First-Time Role:** `TRUE`
*   **First-Time Evidence Quote:** "its first-ever Chief Customer Officer"
*   **First-Time Evidence Basis:** Explicitly states first-ever CCO position.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `STRONG` (Explicit CS + first-ever role)
*   **Confounding Check:** Earnings occurred on 2019-11-05 (42 days prior). No confounding earnings within $\pm 5$ trading days.
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 2. Twilio (TWLO)
*   **Event ID:** `evt_002`
*   **Adoption Date:** 2020-03-04
*   **Announcement Timing:** `UNKNOWN`
*   **Timing Source:** No cited timestamp in source (https://www.twilio.com/en-us/company/press/releases/twilio-appoints-glenn-weinstein-chief-customer-officer)
*   **Effective Event Date (t=0):** 2020-03-04
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `MODERATE` (Explicit CS, but no organizational novelty stated in source)
*   **Confounding Check:** Earnings occurred on 2020-02-13. No confounding earnings within $\pm 5$ trading days.
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 3. Splunk (SPLK)
*   **Event ID:** `evt_003`
*   **Adoption Date:** 2020-09-24
*   **Announcement Timing:** `UNKNOWN`
*   **Timing Source:** No cited timestamp in source (https://www.splunk.com/en_us/newsroom/press-releases/2020/splunk-appoints-john-sabino-chief-customer-officer.html)
*   **Effective Event Date (t=0):** NA (Delisted)
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `MODERATE`
*   **Confounding Check:** Earnings occurred on 2020-08-26. No confounding earnings within $\pm 5$ trading days.
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 4. Workday (WDAY)
*   **Event ID:** `evt_004`
*   **Adoption Date:** 2022-01-13
*   **Announcement Timing:** `UNKNOWN`
*   **Timing Source:** No cited timestamp in source (https://www.workday.com/en-us/company/newsroom/press-releases/press-release-details.html?id=1230495)
*   **Effective Event Date (t=0):** 2022-01-13
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `MODERATE`
*   **Confounding Check:** Earnings occurred on 2021-11-18. No confounding earnings within $\pm 5$ trading days.
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 5. Zendesk (ZEN)
*   **Event ID:** `evt_005`
*   **Adoption Date:** 2019-02-14
*   **Announcement Timing:** `UNKNOWN`
*   **Timing Source:** No cited timestamp in source (https://www.zendesk.com/company/press/zendesk-appoints-elisabeth-zornes-as-chief-customer-officer/)
*   **Effective Event Date (t=0):** NA (Delisted)
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** FALSE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `WEAK` (Generic customer experience CCO, no explicit customer success responsibility mentioned)
*   **Confounding Check:** Earnings occurred on 2019-02-05. No confounding earnings within $\pm 5$ trading days.
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 6. PagerDuty (PD)
*   **Event ID:** `evt_006`
*   **Adoption Date:** 2025-03-10
*   **Announcement Timing:** `BEFORE_CLOSE`
*   **Timing Source:** BusinessWire timestamp March 10, 2025, 08:00 AM EDT (https://www.businesswire.com/news/home/20250310461803/en/PagerDuty-Appoints-Allison-Corley-as-Chief-Customer-Officer)
*   **Effective Event Date (t=0):** 2025-03-10
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `MODERATE`
*   **Confounding Check:** Earnings occurred on 2025-03-12. **CONFOUNDED** (within 2 trading days).
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 7. Sprinklr (CXM)
*   **Event ID:** `evt_007`
*   **Adoption Date:** 2024-02-05
*   **Announcement Timing:** `UNKNOWN`
*   **Timing Source:** No cited timestamp in source (https://www.sprinklr.com/news/sprinklr-appoints-scott-harvey-chief-customer-officer/)
*   **Effective Event Date (t=0):** 2024-02-05
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `MODERATE`
*   **Confounding Check:** Earnings occurred on 2023-12-06. No confounding earnings within $\pm 5$ trading days.
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 8. UiPath (PATH)
*   **Event ID:** `evt_008`
*   **Adoption Date:** 2023-05-03
*   **Announcement Timing:** `UNKNOWN`
*   **Timing Source:** No cited timestamp in source (https://www.uipath.com/newsroom/uipath-appoints-kelly-ducourty-chief-customer-officer)
*   **Effective Event Date (t=0):** 2023-05-03
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `MODERATE`
*   **Confounding Check:** Earnings occurred on 2023-05-24. No confounding earnings within $\pm 5$ trading days.
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 9. Amplitude (AMPL)
*   **Event ID:** `evt_009`
*   **Adoption Date:** 2022-04-14
*   **Announcement Timing:** `UNKNOWN`
*   **Timing Source:** No cited timestamp in source (https://www.amplitude.com/press/amplitude-appoints-lambert-walsh-chief-customer-officer)
*   **Effective Event Date (t=0):** NA (Insufficient returns history)
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `MODERATE`
*   **Confounding Check:** Earnings occurred on 2022-05-04. No confounding earnings within $\pm 5$ trading days.
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 10. PTC (PTC)
*   **Event ID:** `evt_010`
*   **Adoption Date:** 2019-11-18
*   **Announcement Timing:** `UNKNOWN`
*   **Timing Source:** No cited timestamp in source (https://www.ptc.com/en/news/2019/ptc-announces-field-leadership-updates)
*   **Effective Event Date (t=0):** 2019-11-18
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `MODERATE`
*   **Confounding Check:** Earnings occurred on 2019-10-23. No confounding earnings within $\pm 5$ trading days.
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 11. Dynatrace (DT)
*   **Event ID:** `evt_011`
*   **Adoption Date:** 2025-04-22
*   **Announcement Timing:** `UNKNOWN`
*   **Timing Source:** No cited timestamp in source (https://www.dynatrace.com/news/press-release/dynatrace-appoints-steve-mcmahon-chief-customer-officer/)
*   **Effective Event Date (t=0):** 2025-04-22
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `MODERATE`
*   **Confounding Check:** Earnings occurred on 2025-05-14. No confounding earnings within $\pm 5$ trading days.
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 12. BlackLine (BL)
*   **Event ID:** `evt_012`
*   **Adoption Date:** 2024-05-06
*   **Announcement Timing:** `UNKNOWN`
*   **Timing Source:** No cited timestamp in source (https://www.blackline.com/news/blackline-appoints-jimmy-duan-chief-customer-officer)
*   **Effective Event Date (t=0):** 2024-05-06
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `MODERATE`
*   **Confounding Check:** Earnings occurred on 2024-05-02. **CONFOUNDED** (within 2 trading days).
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 13. Zscaler (ZS)
*   **Event ID:** `evt_013`
*   **Adoption Date:** 2024-01-31
*   **Announcement Timing:** `UNKNOWN`
*   **Timing Source:** No cited timestamp in source (https://www.zscaler.com/press-releases/zscaler-appoints-steve-mcmahon-chief-customer-success-officer)
*   **Effective Event Date (t=0):** 2024-01-31
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `MODERATE`
*   **Confounding Check:** Earnings occurred on 2024-02-29. No confounding earnings within $\pm 5$ trading days.
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 14. Zuora (ZUO)
*   **Event ID:** `evt_014`
*   **Adoption Date:** 2019-08-20
*   **Announcement Timing:** `UNKNOWN`
*   **Timing Source:** No cited timestamp in source (https://www.zuora.com/about/news/press-releases/zuora-appoints-tom-krackeler-as-chief-customer-officer)
*   **Effective Event Date (t=0):** NA (Delisted)
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `MODERATE`
*   **Confounding Check:** Earnings occurred on 2019-08-28. **CONFOUNDED** (within 5 trading days).
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

### 15. Teradata (TDC)
*   **Event ID:** `evt_016`
*   **Adoption Date:** 2022-01-11
*   **Announcement Timing:** `UNKNOWN`
*   **Timing Source:** No cited timestamp in source (https://www.teradata.com/News/Teradata-Appoints-Michael-Hutchinson-as-Chief-Customer-Officer)
*   **Effective Event Date (t=0):** 2022-01-11
*   **First-Time Role:** `UNKNOWN`
*   **First-Time Evidence Quote:** "No explicit statement in source"
*   **First-Time Evidence Basis:** Source does not mention if position is new or pre-existing.
*   **CSM Explicit:** TRUE
*   **Retention Responsibility:** FALSE
*   **Adoption Strength:** `MODERATE`
*   **Confounding Check:** Earnings occurred on 2022-02-07. No confounding earnings within $\pm 5$ trading days.
*   **Audit Status:** Verified by Sohum Vivek Dhole on 2026-07-17.

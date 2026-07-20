# Paper Audit & Reconciliation Report

This report documents the numerical, citation, compilation, and layout verification of the academic research writing sample: **"Does Customer Success Management Pay? An Empirical Pilot Event Study and Proposed Causal Panel Framework"** by Sohum Vivek Dhole.

---

## 1. Document Metrics

*   **Authoritative Manuscript:** paper/CSM_Pilot_Research_Paper.md
*   **Word Count Reporting:**
    *   **Main Text Prose Word Count:** 6759 words (Documented Method: sum of the 12 body sections of the manuscript, excluding abstract, tables, figures, bibliography, and appendices)
    *   **Total Manuscript Prose Word Count:** 7673 words
    *   **Total Markdown whitespace-delimited tokens:** 8722 tokens (Documented Method: total whitespace-separated tokens of the compiled Markdown file including markup, tables, and references)
*   **Target Word Count (Main Text Prose):** 6,000–8,000 words (Status: **PASSED**)
*   **PDF Page Count:** 23 pages
*   **DOCX Page Count:** 31 pages (Verified exact pagination)
*   **Tables Included:** Four main-text tables (Table 1, Table 2, Table 3, Table 4) and one appendix table (Table A1)
*   **Figures Included:** 3 (Figure 1, Figure 2, Figure 3)

---

## 2. Numerical Reconciliation Validation

Every statistical value in the manuscript has been validated directly against the audited event database (data/raw/csm_events.csv) and regression results tables (results/tables/event_study_results.csv).

| Parameter | CSV Reference Value | Manuscript Value | Validation Status |
| :--- | :---: | :---: | :---: |
| Total Verified Events | 15 | 15 | PASSED |
| Included Usable-Return Sample ($N$) | 11 | 11 | PASSED |
| Excluded Events | 4 | 4 | PASSED |
| Clean Non-Confounded Sample ($N$) | 9 | 9 | PASSED |
| Mean CAR [-3, +3] (Complete Sample) | -0.7196% | -0.7196% | PASSED |
| Mean CAR [-3, +3] (Clean Sample) | 0.0193% | 0.0193% | PASSED |
| Median CAR [-3, +3] (Clean Sample) | 1.8212% | 1.8212% | PASSED |
| Shift-UNKNOWN Mean CAR [-3, +3] | -1.1610% | -1.1610% | PASSED |
| Shift-UNKNOWN Median CAR [-3, +3] | 0.6938% | 0.6938% | PASSED |
| Clean Sample MDE ([-3, +3] window) | 4.71% | 4.71% | PASSED |
| Exact Power (N=9, effect=1.5%) | 14.67% | 14.67% | PASSED |
| Smallest N for 80% Power (effect=1.5%) | 71 | 71 | PASSED |
| HubSpot (evt_001) CAR [-3, +3] | 3.0058% | 3.0058% | PASSED |
| UiPath (evt_008) CAR [-3, +3] | -6.5282% | -6.5282% | PASSED |

---

## 3. Dynamic OLS Diagnostics Verification (Appendix B)

We verified programmatically that the OLS parameter table (Table A1) in Appendix B matches the outputs calculated directly from the stock returns data.

| Event ID | Ticker | Calculated Beta | Calculated R-squared | Manuscript Status |
| :--- | :--- | :---: | :---: | :---: |
| `evt_001` | HUBS | 1.6249 | 0.3496 | PASSED |
| `evt_002` | TWLO | 1.6848 | 0.2381 | PASSED |
| `evt_004` | WDAY | 1.5048 | 0.3625 | PASSED |
| `evt_006` | PD | 1.3790 | 0.2192 | PASSED |
| `evt_007` | CXM | 0.9940 | 0.0588 | PASSED |
| `evt_008` | PATH | 2.1890 | 0.4213 | PASSED |
| `evt_010` | PTC | 1.4889 | 0.3806 | PASSED |
| `evt_011` | DT | 0.7867 | 0.1282 | PASSED |
| `evt_012` | BL | 1.9622 | 0.3056 | PASSED |
| `evt_013` | ZS | 1.8581 | 0.2114 | PASSED |
| `evt_016` | TDC | 1.0894 | 0.0306 | PASSED |

---

## 4. Citation & Reference Verification

*   **Total References Listed:** 15 (Fornell & Larcker 1981 removed as irrelevant and uncited)
*   **Total References Cited in Text:** 15 (Reconciled: all cited in text)
*   **Verification Method:** Crossref metadata checked plus manual validation of stable URLs/DOIs on publisher portals.
*   **Bibliography Verification Status:** **PASSED**

---

## 5. Compilation and Layout Verification

*   **DOCX Layout Check:** Margins set to 1 inch (2.5 cm). Times New Roman 11pt font, double line spacing (1.5). All table headers are bold. Rendered page count is honestly reported as 31.
*   **PDF Layout Check:** Compiled via ReportLab using a custom `NumberedCanvas` showing `"Page X of Y"` and running headers. Margins set to 2.5 cm. Tables styled with clean backgrounds and grid lines. No orphan headings (`keepWithNext=True` applied to all headings).
*   **Figure 2 Validation:** Confirmed programmatically that Figure 2 (`paper/figures/car_plot_clean_[-1,1].png`) is regenerated from the clean non-confounded sample ($N=9$) for the $[-1, +1]$ window and correctly represents the Average Cumulative Standardized Abnormal Returns (CSAR).
*   **Figure 3 Visual Inspection:** Figure 3 ("Proposed Staggered DiD Causal Identification Design") has been redrawn as a vector line plot depicting treated/control trajectories, staggered cohort timing (Cohort B at t=4), pre-treatment matching window, and pre-trend diagnostic shading. Verified visually that all labels, timeline ticks, and arrows are fully readable at 100% zoom with no overlapping text.
*   **Email Replacement Check:** Verified that all occurrences of author email placeholder have been replaced with `dholesohum@gmail.com` across Markdown, PDF, and DOCX. No placeholder addresses remain.
*   **Zero-Em-Dash (U+2014) Verification:** Verified that the em-dash character (`—`) is entirely absent (0 occurrences) from the Markdown source, PDF text, DOCX XML elements, and DOCX extracted text. All instances were replaced with context-appropriate punctuation (colons, commas, semicolons, and parentheses) to ensure strict compliance and typographical elegance.
*   **Malformed String Scans:** Scanned Markdown, DOCX extracted text, and PDF extracted text for malformed strings (S&P;, LaTeX 'ext{', or local file paths 'file:///'). Compiled formats (PDF and DOCX plain text) were additionally scanned for raw markdown formatting elements like double asterisks '**' and vertical pipes '|'. Legitimate Markdown table structures in the .md source file were explicitly distinguished and allowed, while ensuring no raw formatting markers leaked into the final rendered PDF or DOCX text. All scans passed.

---

## 6. Scientific-Integrity Confirmation

We confirm that all core scientific results have been preserved:
*   Total verified events ($N=15$), usable-return sample ($N=11$), and clean non-confounded sample ($N=9$) remain unchanged.
*   All mean and median Cumulative Abnormal Returns (CARs) and their statistical significance indicators (Patell, BMP, and Wilcoxon) remain unchanged.
*   The Minimum Detectable Effect (approx. 4.71% MDE) and exact statistical power (approx. 14.67% at $N=9$ and 1.5% effect) remain unchanged.
*   The programmatic sample size requirement for 80% power remains exactly $N=71$.
*   No new citations, theoretical claims, or empirical results have been added.

---

## 7. Audit Verdict

Based on the numerical reconciliation, OLS diagnostics, power calculations, reference checks, and layout scans, the final working paper is:

**Verdict:** **READY**



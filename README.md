# Does Customer Success Management Pay? An Empirical Pilot Event Study and Proposed Causal Panel Framework

**Author:** Sohum Vivek Dhole  
**Proposed Supervisor:** Prof. Yves Van Vaerenbergh  
**Target institution:** KU Leuven, Faculty of Economics and Business  

> **Context & Note:** This repository represents an independent working paper and PhD application project for vacancy BAP-2026-416. It is not an official KU Leuven publication or affiliated institutional work.

This repository houses a modular Python project designed to conduct a rigorous, empirical analysis of CSM-related strategic leadership announcements. Specifically, it executes a completed short-term market event study testing investor response (abnormal stock returns) to executive leadership announcements, and details proposed PhD research extensions including a staggered Difference-in-Differences (DiD) causal panel, matching, and NLP components.

The project is structured to meet high academic standards of transparency, reproducibility, and methodological rigor, supporting a PhD application for vacancy BAP-2026-416 at KU Leuven, Faculty of Economics and Business.

---

## 1. Research Protocol & Summary of Findings

### Stage 1: Short-Term Market Response (Completed Event Study Pilot)
We examine the immediate stock market reaction to verified CSM-related strategic leadership announcements (e.g., CCO and VP CSM appointments) using standard event study methodology:
*   **Sample Breakdown:**
    *   15 verified announcements in the raw dataset.
    *   11 events with usable daily return data.
    *   9 clean non-confounded events (excluding events with confounding news like earnings or mergers within $\pm 5$ trading days).
*   **Estimation Window:** $[-250, -30]$ trading days relative to the announcement date.
*   **Event Windows:** $[-1, +1]$, $[-3, +3]$, and $[-5, +5]$ trading days.
*   **Expected Returns Model:** Standard market model estimated via Ordinary Least Squares (OLS) relative to the S&P 500 benchmark.
*   **Timing Adjustments:** Publications after market close (`AFTER_CLOSE`) shift event day $t=0$ to the next trading session. Pre-market/intraday publications (`BEFORE_CLOSE`) retain the dated day as $t=0$. Announcements with missing timestamps (`UNKNOWN`) retain the dated day as $t=0$, but trigger a timing sensitivity check shifting $t=0$ forward by +1 trading day.
*   **Significance Inference:** Parametric tests (Patell's Z, Boehmer-Musumeci-Poulsen (BMP) standardized cross-sectional test adjusting for event-induced variance) and non-parametric tests (Wilcoxon Signed-Rank).
*   **Signal Isolation:** Drop and report confounded announcements separately.
*   **Verified Empirical Findings:**
    *   Clean mean CAR $[-3,+3]$ = 0.0193% ($N=9$ clean events).
    *   Complete mean CAR $[-3,+3]$ = -0.7196% ($N=11$ usable events).
    *   Timing-sensitivity mean CAR $[-3,+3]$ = -1.1610%.
    *   **Conclusion:** No statistically significant average investor reaction is detected across any event window.
    *   **Statistical Power & Interpretation:** The clean pilot sample contains $N=9$ events, yielding a minimum detectable effect (MDE) of approximately 4.71%. Failure to reject the null hypothesis is not evidence of a zero effect; rather, the pilot is underpowered to detect small or moderate abnormal returns, and results apply strictly to this selective sample.

### Stage 2: Long-Term Causal Performance & Methodology (Proposed PhD Extensions)
The following components are proposed PhD research extensions, not completed empirical findings:
*   **Proposed Matching Design:** 1-to-1 Nearest-Neighbour matching using standardized Mahalanobis distance on strictly pre-treatment covariates (e.g., firm size, operating margin, revenue growth, and leverage) averaged over pre-treatment periods prior to adoption. The methodology will incorporate balance diagnostics, common-support assessment, calipers, standardized mean differences (SMDs), variance ratios, and no arbitrary missing-value imputation.
*   **Proposed Estimation Specifications:**
    *   *Principal:* Staggered event-time Difference-in-Differences (DiD) ATT coefficients (e.g., Callaway & Sant'Anna, 2021) to capture dynamic long-term causal effects.
    *   *Benchmark:* Two-Way Fixed Effects (TWFE) regression incorporating firm and year-quarter fixed effects.
*   **Proposed Data Requirements:** Compustat/CRSP or an appropriately constructed SEC XBRL panel would be required for the proposed long-term PhD analysis to build a multi-year panel.
*   **Proposed Textual/NLP Analysis:** Dictionary-based textual analysis of SEC filings and earnings call transcripts to quantify CSM strategic emphasis over time.

---

## 2. Repository Structure

```text
csm-causal-analysis/
├── README.md                     # Research overview and reproduction guide
├── pyproject.toml                # Project metadata, dependencies, build settings
├── LICENSE                       # MIT License
├── config/
│   └── config.yaml               # Econometric parameters, windows, random seeds
├── data/
│   └── raw/                      # Curated event dataset with verified source metadata (csm_events.csv)
├── docs/
│   ├── data_dictionary.md        # Data dictionary and variable schema
│   └── provenance_ledger.md      # Audit log and manual verification URLs for events
├── src/
│   ├── __init__.py
│   ├── data/
│   │   ├── __init__.py
│   │   └── data_loader.py        # Loading stock returns, financials, and events
│   ├── event_study/
│   │   ├── __init__.py
│   │   └── calculator.py         # Standard OLS market-model calculations
│   ├── causal/
│   │   ├── __init__.py
│   │   ├── matching.py           # Nearest-neighbor covariate matching algorithms
│   │   └── did_estimator.py      # TWFE, event-time DiD, and placebo estimators
│   ├── nlp/
│   │   ├── __init__.py
│   │   └── analyzer.py           # Text dictionary counter signatures (Planned Work)
│   └── visualization/
│       ├── __init__.py
│       └── plots.py              # Event study CAR and parallel trends charts
├── scratch/
│   ├── download_and_cache.py     # Script to fetch and cache market return data locally
│   ├── run_analysis.py           # Main replication script for event-study calculation
│   ├── calculate_power.py        # Statistical power and MDE calculator
│   └── generate_figures.py       # Script to generate event-study CAR plots
├── tests/
│   ├── __init__.py
│   ├── test_event_study.py       # Unit tests for OLS and CAR calculators
│   └── test_causal.py            # Unit tests for matching and DiD logic
├── app/
│   └── dashboard.py              # Streamlit dashboard explorer
├── results/
│   ├── figures/                  # Generated plots (event study CARs)
│   └── tables/                   # Generated event-study result tables (CSV)
└── paper/
    ├── CSM_Pilot_Research_Paper.md
    ├── CSM_Pilot_Research_Paper.docx
    ├── CSM_Pilot_Research_Paper.pdf
    ├── paper_audit_report.md
    ├── references_verified.md
    ├── figures/
    └── tables/
```

---

## 3. Replication and Execution Instructions

### A. Environment Setup
Create a virtual environment and install the package dependencies in editable mode:
```bash
# Create environment
python -m venv venv

# Activate environment
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On Linux / macOS:
source venv/bin/activate

# Install package and dev requirements
pip install -e ".[dev]"
```

### B. Retrieve Market-Return Data Locally
Cached market-return data are not redistributed through GitHub due to third-party data distribution limits. Users must retrieve the required market-return data locally using the supplied download script:
```bash
python scratch/download_and_cache.py
```
This script downloads daily market and equity return data locally. Note that the repository does not currently include or reproduce a completed historical quarterly financial panel; Compustat/CRSP or an appropriately constructed SEC XBRL panel would be required for the proposed long-term PhD analysis.

### C. Run Estimators & Generate Tables
Execute the Python replication runner to calculate abnormal returns and save output tables:
```bash
# Run unit tests to check math accuracy
pytest

# Execute calculations and generate tables/figures
python scratch/run_analysis.py
```

### D. Launch Streamlit Dashboard
Launch the interactive dashboard to browse events, explore abnormal returns, and view the proposed PhD research methodology:
```bash
streamlit run app/dashboard.py
```

---

## 4. Research Rules & Data Integrity

1.  **No Fabrication:** No events, dates, URLs, quotes, or financials are fabricated. The raw CSV contains direct links and manual audit tags.
2.  **Explicit Verification:** All events are manually audited for public-listing status, exact disclosure dates, and confounding events within $\pm 5$ trading days.
3.  **Honest Reporting:** The completed event study pilot provides no statistically significant evidence of an average investor reaction to the examined CSM-related strategic leadership announcements. Clean mean CAR $[-3,+3] = 0.0193\%$, complete mean CAR $[-3,+3] = -0.7196\%$, and timing-sensitivity mean CAR $[-3,+3] = -1.1610\%$. Failing to reject the null is not proof of zero; the clean pilot sample ($N=9$) is underpowered (minimum detectable effect of approximately 4.71%) to detect small or moderate returns, and results apply only to this selective sample.

---

## 5. Data and Licensing

*   **Announcement Metadata & Provenance:** Announcement metadata and coding are accompanied by source URLs and a detailed provenance ledger (`docs/provenance_ledger.md`).
*   **Third-Party Market Data:** Third-party market-price data are not redistributed. Users retrieving third-party data must comply with the relevant data provider’s terms of use.
*   **Open-Source Code License:** The repository's original code is released under the included MIT License.
*   **Citations & Academic Content:** Academic articles are cited throughout the documentation and paper, but no copyrighted journal PDFs are included in the repository.

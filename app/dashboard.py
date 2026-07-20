import streamlit as st
import pandas as pd
import numpy as np
import os
import yaml

# Configure Page
st.set_page_config(
    page_title="CSM Causal Analysis Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Theme Styling
st.markdown("""
<style>
    .main {
        background-color: #fcfcfc;
    }
    h1 {
        color: #1e3d59;
        font-family: 'Outfit', 'Inter', sans-serif;
        font-weight: 700;
    }
    h2, h3 {
        color: #17b978;
        font-family: 'Outfit', 'Inter', sans-serif;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 8px;
        border: 1px solid #eef2f3;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.02);
    }
    .warning-box {
        background-color: #fff3cd;
        color: #856404;
        padding: 15px;
        border-radius: 8px;
        border: 1px solid #ffeeba;
        margin-bottom: 15px;
    }
    .error-box {
        background-color: #f8d7da;
        color: #721c24;
        padding: 15px;
        border-radius: 8px;
        border: 1px solid #f5c6cb;
        margin-bottom: 15px;
    }
</style>
""", unsafe_allow_html=True)

def load_config():
    if os.path.exists("config/config.yaml"):
        with open("config/config.yaml", "r") as f:
            return yaml.safe_load(f)
    return {}

def load_events():
    path = "data/raw/csm_events.csv"
    if os.path.exists(path):
        df = pd.read_csv(path)
        df['announcement_date'] = pd.to_datetime(df['announcement_date'])
        return df
    return pd.DataFrame()

def main():
    st.title("Does Customer Success Management Pay?")
    st.subheader("An Econometric Causal Analysis of CSM Announcements, Stock Returns and Firm Value")
    
    st.markdown("""
    *Applicant:* **Sohum Vivek Dhole**  
    *Target PhD Advisor:* **Prof. Yves Van Vaerenbergh (KU Leuven, Faculty of Economics and Business)**
    
    This portal provides replication results for the pilot study investigating the short-term stock market reaction 
    to Customer Success Management (CSM) strategic announcements, and outlines a proposed long-term Difference-in-Differences (DiD) matched-panel design for the full PhD dissertation.
    """)
    
    config = load_config()
    events_df = load_events()
    
    # Sidebar
    st.sidebar.title("Research Hub")
    st.sidebar.markdown("### Navigation")
    tab_selection = st.sidebar.radio(
        "Go to:",
        ["Research Protocol", "CSM Event Database", "Event Study Results", "Causal Performance (Proposed)", "NLP & Disclosures (Proposed)"]
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Research Parameters")
    if config:
        st.sidebar.write(f"**Random Seed:** `{config['random_seed']}`")
        st.sidebar.write(f"**Estimation Window:** `[{config['event_study']['estimation_window']['start']}, {config['event_study']['estimation_window']['end']}]` trading days")
        st.sidebar.write(f"**Benchmark Index:** `{config['event_study']['benchmark_index']}`")
        st.sidebar.write(f"**Minimum Est. Days:** `{config['event_study']['min_estimation_days']}`")
    
    if tab_selection == "Research Protocol":
        st.header("Research Hypotheses & Protocol")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            ### Theoretical Framework
            Customer Success Management (CSM) has transitioned from a tactical SaaS support mechanism to a strategic corporate capability. 
            This study evaluates CSM along two temporal dimensions:
            
            1.  **Short-term Investor Response (Event Study):** Evaluates if announcements of C-level CCO appointments or VP-level hires act as value-enhancing signals to stock market investors.
            2.  **Long-term Financial Value (Proposed Causal Panel):** Uses matched control designs and staggered Difference-in-Differences (DiD) regressions to isolate the causal impact of CSM adoption on revenue growth, operating margin, and sales efficiency.
            """)
        with col2:
            st.markdown("""
            ### Hypotheses
            *   **H1 (Market Signaling):** Public announcements of CSM leadership appointments are associated with positive Cumulative Abnormal Returns (CARs) around the event date.
            *   **H2 (Proposed Causal Performance):** Adopting firms achieve superior long-term revenue growth and operating margins compared to a matched peer control group.
            *   **H3 (Proposed Sales Efficiency):** CSM adoption improves sales efficiency by shifting focus from high-cost customer acquisition to lower-cost expansion/retention.
            """)
            
        st.info("💡 **Aesthetics & Rigor:** This research uses strict manual verification protocols to eliminate look-ahead, duplicate, and survival biases.")
        
    elif tab_selection == "CSM Event Database":
        st.header("Verified CSM Event Database")
        st.markdown(f"Currently displaying the manually verified pilot sample of **{len(events_df)} strategic announcements**.")
        
        if not events_df.empty:
            # Stats count
            c1, c2, c3 = st.columns(3)
            with c1:
                st.metric("Total Verified Events", len(events_df))
            with c2:
                st.metric("Treated Companies", events_df['ticker'].nunique())
            with c3:
                st.metric("Confounded Events Flagged", events_df['confounding_flag'].sum())
                
            # Filter
            show_confounded = st.checkbox("Show confounded events (earnings/M&A announcements within ±5 days)", value=True)
            filtered_df = events_df if show_confounded else events_df[~events_df['confounding_flag']]
            
            st.dataframe(
                filtered_df[['event_id', 'company_name', 'ticker', 'announcement_date', 'announcement_timing', 'adoption_strength', 'confounding_flag', 'verification_status', 'source_url']],
                use_container_width=True
            )
            
            st.markdown("### Individual Event Deep-Dive")
            selected_id = st.selectbox("Select an Event ID to inspect:", filtered_df['event_id'].unique())
            ev_row = filtered_df[filtered_df['event_id'] == selected_id].iloc[0]
            
            st.markdown(f"**Company:** {ev_row['company_name']} (`{ev_row['ticker']}` on {ev_row['exchange']})")
            st.markdown(f"**Original Announcement Date:** `{ev_row['announcement_date'].strftime('%Y-%m-%d')}`")
            st.markdown(f"**Announcement Timing:** `{ev_row['announcement_timing']}` (Source: *{ev_row['timing_source']}*)")
            st.markdown(f"**Adoption Strength:** `{ev_row['adoption_strength']}`")
            st.markdown(f"**First-Time Role:** `{ev_row['first_time_role']}`")
            if str(ev_row['first_time_role']).upper() == 'TRUE':
                st.markdown(f"**First-Time Evidence Quote:** *\"{ev_row['first_time_evidence_quote']}\"*")
            st.markdown(f"**First-Time Evidence Basis:** {ev_row['first_time_evidence_basis']}")
            st.markdown(f"**Supporting Quote:** *\"{ev_row['announcement_text']}\"*")
            st.markdown(f"**Evidence Quote:** *\"{ev_row['evidence_quote']}\"*")
            st.markdown(f"**Evidence Basis:** {ev_row['evidence_basis']}")
            st.markdown(f"**Source URL:** [Read Original Announcement]({ev_row['source_url']})")
            if ev_row['confounding_flag']:
                st.warning(f"⚠️ Confounding alert: {ev_row['confounding_notes']}")
        else:
            st.warning("CSM events CSV not found.")
            
    elif tab_selection == "Event Study Results":
        st.header("Event Study Findings")
        st.markdown("Cumulative Abnormal Returns (CAR) around verified announcement dates using the OLS Market Model against the S&P 500 benchmark.")
        
        # Display warnings
        st.markdown("""
        <div class="warning-box">
            <strong>⚠️ Methodological Limitations and Warnings:</strong>
            <ul>
                <li><strong>Null Finding Interpretation:</strong> The pilot provides no statistically significant evidence of an average investor reaction to the examined CSM-related strategic announcements.</li>
                <li><strong>Failure to Reject is Not Proof of Zero:</strong> Failing to reject the null hypothesis does not prove that the true economic effect of CSM announcements is zero. It indicates only that we cannot distinguish the observed returns from random noise within this sample.</li>
                <li><strong>Underpowered Inference:</strong> With a sample size of N=9 (clean), the Minimum Detectable Effect (MDE) is <strong>4.71%</strong>. Normal market reactions (typically in the range of 1.0% to 2.0%) are underpowered in this small sample.</li>
                <li><strong>Event Classification Uncertainty:</strong> Announcements represent executive leadership hires (CCO/VP), which signal strategic reorganization but do not prove the exact date of first-time CSM adoption.</li>
                <li><strong>Scope Limitation:</strong> Results apply only to this small, selectively observable pilot sample of publicly listed US software firms.</li>
                <li><strong>Hypothesis Status:</strong> H1 is <strong>not supported in the current pilot</strong> (not rejected universally).</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        # Load results if calculated
        results_dir = "results/tables"
        results_file = os.path.join(results_dir, "event_study_results.csv")
        
        if os.path.exists(results_file):
            results_df = pd.read_csv(results_file)
            
            st.markdown("### Aggregated Results Table")
            st.dataframe(results_df, use_container_width=True)
            
            # Show CAR plots
            st.markdown("### Cumulative Abnormal Returns Plot")
            fig_path = "results/figures/car_plot_[-1,1].png"
            if os.path.exists(fig_path):
                st.image(fig_path, caption="CAR over window [-1, +1] (Clean Sample)")
            else:
                st.info("Run the event study pipeline to generate CAR figures.")
                
            st.markdown("### Event-Level Results Table")
            el_file = os.path.join(results_dir, "event_level_results.csv")
            if os.path.exists(el_file):
                el_df = pd.read_csv(el_file)
                st.dataframe(el_df, use_container_width=True)
        else:
            st.info("Event study results table not found. Please run scratch/run_analysis.py first.")
            
    elif tab_selection == "Causal Performance (Proposed)":
        st.header("Proposed Staggered DiD Causal Panel Design")
        
        # Display prominent warning
        st.markdown("""
        <div class="error-box">
            <strong>❌ Long-Term Causal Analysis Pending Valid Historical Data:</strong><br>
            Standard free APIs (such as Yahoo Finance) truncate quarterly financial statements to the last 4-5 quarters. For events occurring in 2019-2022, this truncation prevents the extraction of genuine pre-treatment covariates or post-treatment observations. 
            Consequently, no valid causal panel can be estimated using free API data without look-ahead or post-treatment matching bias.<br><br>
            <strong>Proposed Remedy for the PhD Dissertation:</strong> The full project will access institutional databases like <strong>Compustat</strong> and <strong>CRSP</strong> via Wharton Research Data Services (WRDS) to obtain historical quarterly accounting panels back to 2018.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        ### Proposed Panel Methodology Specification
        
        #### 1. Coarsened Exact Matching (CEM) & Nearest Neighbor Design
        We specify matching treated firms with control peers strictly based on **pre-treatment characteristics** (log of total assets, operating margin, revenue growth, and leverage) averaged over the 4-8 quarters *prior* to adoption. 
        *   **Caliper matching:** Matches will be selected using standardized covariates with matching scale parameters fit on the combined eligible treated and control sample.
        *   **Balance Diagnostics:** We will report Standardized Mean Differences (SMD) and common-support density maps before and after matching.
        
        #### 2. Staggered-Adoption Econometric Estimator
        Because firms announce CSM appointments at different times, standard Two-Way Fixed Effects (TWFE) regressions can yield biased estimates under heterogeneous or dynamic treatment effects. 
        *   **Primary Estimator:** Callaway and Sant'Anna (2021) cohort-specific ATT estimator, decomposing treatment effects into group-time cohorts.
        *   **Clustered Standard Errors:** Standard errors will be clustered at the firm level ($G$ clusters) to control for within-firm serial correlation.
        *   **Placebo Checks:** Adoption dates will be shifted backward by 2 years to run placebo regressions and validate parallel trends.
        """)
        
    elif tab_selection == "NLP & Disclosures (Proposed)":
        st.header("Proposed NLP Orientation & Dictionary Scans")
        st.markdown("Automated text scanning of SEC Form 10-K filings to measure customer success and retention language intensity.")
        
        st.info("📣 **Proposed Research Extension:** The NLP document scraping module is designated as planned future work for the full PhD project. It will extract annual reports directly from EDGAR, score them using a customer success orientation dictionary, and validate the dictionary against manually annotated paragraphs to report precision and recall statistics.")
        
        st.markdown("""
        ### Target Dictionary Key Terms
        *   `customer success` / `customer success manager` / `chief customer officer`
        *   `customer retention` / `net revenue retention` / `gross revenue retention`
        *   `customer health` / `churn rate` / `expansion revenue`
        """)

if __name__ == "__main__":
    main()

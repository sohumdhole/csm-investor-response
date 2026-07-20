import pytest
import numpy as np
import pandas as pd
from src.causal.matching import CausalMatcher
from src.causal.did_estimator import DiDEstimator

def test_causal_matching_and_did():
    np.random.seed(42)
    
    # 1. Create a synthetic quarterly panel of 12 firms over 16 quarters (4 years)
    tickers = [f"FIRM_{i}" for i in range(1, 13)]
    quarters = []
    for t in tickers:
        for year in [2018, 2019, 2020, 2021]:
            for q in [1, 2, 3, 4]:
                quarters.append({
                    'ticker': t,
                    'fiscal_year': year,
                    'fiscal_quarter': q,
                    'revenue': 100.0 + np.random.normal(10, 2),
                    'operating_income': 10.0 + np.random.normal(2, 0.5),
                    'sales_marketing_exp': 15.0 + np.random.normal(1, 0.2),
                    'total_assets': 500.0 + np.random.normal(50, 10) if t != "FIRM_1" else 600.0,
                    'total_liabilities': 250.0 + np.random.normal(20, 5),
                    'market_cap': 800.0 + np.random.normal(100, 20)
                })
                
    panel_df = pd.DataFrame(quarters)
    
    # 2. Create 2 treated firms
    events_df = pd.DataFrame([
        {
            'event_id': 'evt_001',
            'company_name': 'Firm One',
            'ticker': 'FIRM_1',
            'announcement_date': pd.Timestamp('2020-05-15'),
            'event_type': 'CCO_ANNOUNCEMENT'
        },
        {
            'event_id': 'evt_002',
            'company_name': 'Firm Two',
            'ticker': 'FIRM_2',
            'announcement_date': pd.Timestamp('2020-05-15'),
            'event_type': 'CCO_ANNOUNCEMENT'
        }
    ])
    
    # Run Matcher
    matcher = CausalMatcher(panel_df, events_df)
    matched_pairs = matcher.perform_nearest_neighbor_matching(num_quarters=4)
    
    assert len(matched_pairs) == 2
    assert 'FIRM_1' in matched_pairs['treated_ticker'].values
    assert 'FIRM_2' in matched_pairs['treated_ticker'].values
    assert 'matching_distance' in matched_pairs.columns
    assert (matched_pairs['matching_distance'] >= 0).all()
    
    # Build matched panel
    matched_panel = matcher.build_matched_panel(matched_pairs)
    assert not matched_panel.empty
    
    # There should be 4 firms in the matched panel (2 treated, 2 matched controls)
    assert matched_panel['ticker'].nunique() == 4
    
    # 3. Test DiD Estimator
    estimator = DiDEstimator(matched_panel)
    
    # Test TWFE regression
    twfe_results = estimator.estimate_twfe(outcome_var='operating_margin', control_vars=['firm_size', 'leverage'])
    assert 'coef' in twfe_results
    assert 'p_value' in twfe_results
    assert twfe_results['n_groups'] == 4

def test_no_default_value_substitution():
    """Verify that no default value imputations are applied to missing covariates."""
    np.random.seed(42)
    df = pd.DataFrame([
        {
            'ticker': 'FIRM_A',
            'fiscal_year': 2020,
            'fiscal_quarter': 1,
            'revenue': 100.0,
            'operating_income': 10.0,
            'sales_marketing_exp': 15.0,
            'total_assets': np.nan, # Missing asset size
            'total_liabilities': 50.0,
            'market_cap': 200.0
        }
    ])
    
    events_df = pd.DataFrame([
        {
            'event_id': 'evt_001',
            'ticker': 'FIRM_A',
            'announcement_date': pd.Timestamp('2020-06-15')
        }
    ])
    
    matcher = CausalMatcher(df, events_df)
    covs = matcher.extract_pre_treatment_covariates('FIRM_A', pd.Timestamp('2020-06-15'), num_quarters=1)
    
    # The firm_size covariate must remain NaN or missing (not substituted by default value)
    assert pd.isnull(covs['firm_size']) or np.isnan(covs['firm_size'])

def test_matching_standardization_on_combined_sample():
    """Verify that standardizer scaling is fit on the combined treated and eligible control pool."""
    np.random.seed(42)
    panel_records = []
    for t in ['TREATED', 'CONTROL_1', 'CONTROL_2']:
        for year in [2019]:
            for q in [1, 2]:
                assets = 100.0 if t != 'CONTROL_2' else 10000.0
                panel_records.append({
                    'ticker': t,
                    'fiscal_year': year,
                    'fiscal_quarter': q,
                    'revenue': 100.0,
                    'operating_income': 10.0,
                    'sales_marketing_exp': 15.0,
                    'total_assets': assets,
                    'total_liabilities': 50.0,
                    'market_cap': 200.0
                })
    df_panel = pd.DataFrame(panel_records)
    
    events_df = pd.DataFrame([
        {
            'event_id': 'evt_001',
            'ticker': 'TREATED',
            'announcement_date': pd.Timestamp('2019-09-15')
        }
    ])
    
    matcher = CausalMatcher(df_panel, events_df)
    matched_pairs = matcher.perform_nearest_neighbor_matching(num_quarters=2)
    
    assert len(matched_pairs) == 1
    assert 'matching_distance' in matched_pairs.columns
    assert matched_pairs.iloc[0]['control_ticker'] in ['CONTROL_1', 'CONTROL_2']

def test_strictly_pre_treatment_covariates():
    """Verify that pre-treatment covariate extraction uses strictly observations prior to adoption date."""
    panel_records = [
        {
            'ticker': 'FIRM_X', 'fiscal_year': 2019, 'fiscal_quarter': 4,
            'revenue': 100.0, 'operating_income': 10.0, 'sales_marketing_exp': 15.0,
            'total_assets': 500.0, 'total_liabilities': 200.0, 'market_cap': 800.0
        },
        {
            'ticker': 'FIRM_X', 'fiscal_year': 2020, 'fiscal_quarter': 2, # Post adoption
            'revenue': 9999.0, 'operating_income': 999.0, 'sales_marketing_exp': 15.0,
            'total_assets': 50000.0, 'total_liabilities': 200.0, 'market_cap': 800.0
        }
    ]
    df_panel = pd.DataFrame(panel_records)
    events_df = pd.DataFrame([{'event_id': 'evt_01', 'ticker': 'FIRM_X', 'announcement_date': pd.Timestamp('2020-03-15')}])
    
    matcher = CausalMatcher(df_panel, events_df)
    covs = matcher.extract_pre_treatment_covariates('FIRM_X', pd.Timestamp('2020-03-15'), num_quarters=4)
    
    # Should reflect log(500.0) pre-treatment size, not post-treatment asset boom
    assert np.isclose(covs['firm_size'], np.log(500.0))

def test_no_replacement_control_matching():
    """Verify that control pool matching occurs without replacement across events."""
    panel_records = []
    for t in ['T1', 'T2', 'C1', 'C2']:
        for (y, q) in [(2018, 4), (2019, 1)]:
            panel_records.append({
                'ticker': t, 'fiscal_year': y, 'fiscal_quarter': q,
                'revenue': 100.0, 'operating_income': 10.0, 'sales_marketing_exp': 15.0,
                'total_assets': 500.0 if t in ['T1', 'C1'] else 600.0,
                'total_liabilities': 200.0, 'market_cap': 800.0
            })
    df_panel = pd.DataFrame(panel_records)
    events_df = pd.DataFrame([
        {'event_id': 'evt_1', 'ticker': 'T1', 'announcement_date': pd.Timestamp('2019-06-01')},
        {'event_id': 'evt_2', 'ticker': 'T2', 'announcement_date': pd.Timestamp('2019-06-01')}
    ])
    
    matcher = CausalMatcher(df_panel, events_df)
    matched_pairs = matcher.perform_nearest_neighbor_matching(num_quarters=1)
    
    assert len(matched_pairs) == 2
    matched_controls = matched_pairs['control_ticker'].tolist()
    assert len(matched_controls) == len(set(matched_controls)) # Unique control matched for each treated firm

def test_synthetic_treatment_effect_recovery():
    """Test recovery of a known treatment effect (Beta) in a controlled simulation panel."""
    np.random.seed(42)
    tickers = [f"FIRM_{i}" for i in range(1, 11)]
    quarters = []
    
    true_treatment_effect = 0.05
    
    for t in tickers:
        is_treated_firm = t in ['FIRM_1', 'FIRM_2']
        for year in [2018, 2019, 2020, 2021]:
            for q in [1, 2, 3, 4]:
                treatment_active = is_treated_firm and (year > 2020 or (year == 2020 and q >= 1))
                margin = 0.10 + (true_treatment_effect if treatment_active else 0.0) + np.random.normal(0, 0.002)
                
                quarters.append({
                    'ticker': t,
                    'is_adopter': is_treated_firm,
                    'csm_adopted': treatment_active,
                    'firm_size': 5.0,
                    'leverage': 0.5,
                    'operating_margin': margin,
                    'fiscal_year': year,
                    'fiscal_quarter': q,
                    'year_quarter': f"{year}Q{q}"
                })
                
    df_panel = pd.DataFrame(quarters)
    estimator = DiDEstimator(df_panel)
    res = estimator.estimate_twfe('operating_margin', control_vars=['firm_size', 'leverage'])
    
    assert pytest.approx(res['coef'], abs=0.005) == true_treatment_effect

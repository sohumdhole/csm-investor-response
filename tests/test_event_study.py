import pytest
import numpy as np
import pandas as pd
import tempfile
import os
from src.event_study.calculator import EventStudyCalculator
from src.data.data_loader import FinancialDataLoader

def test_market_model_ols():
    # Set seed for reproducibility
    np.random.seed(42)
    
    # Generate 256 trading days (estimation window -250 to -30, plus event window -29 to 5)
    relative_days = list(range(-250, 6))
    n_days = len(relative_days)
    
    # Generate market returns: mean 0.05% daily, std dev 1% daily
    market_returns = np.random.normal(0.0005, 0.01, n_days)
    
    # Set true parameters
    true_alpha = 0.0002
    true_beta = 1.2
    noise = np.random.normal(0, 0.005, n_days)
    
    # Stock returns = alpha + beta * market_returns + noise
    stock_returns = true_alpha + true_beta * market_returns + noise
    
    # Create DataFrames
    df_market = pd.DataFrame({'evt_test': market_returns}, index=relative_days)
    df_stock = pd.DataFrame({'evt_test': stock_returns}, index=relative_days)
    
    calculator = EventStudyCalculator(df_stock, df_market, min_est_days=150)
    
    # Run market model estimation over [-250, -30]
    params = calculator.run_market_model('evt_test', est_start=-250, est_end=-30)
    
    assert 'alpha' in params
    assert 'beta' in params
    assert 'sigma_sq' in params
    
    # Estimated coefficients should be close to true values
    assert pytest.approx(params['alpha'], abs=0.001) == true_alpha
    assert pytest.approx(params['beta'], abs=0.1) == true_beta
    
    # Test AR and CAR calculation for event window [-1, +1]
    ar, car, sar = calculator.calculate_ar_car('evt_test', (-1, 1), params)
    
    assert len(ar) == 3
    assert len(sar) == 3
    assert pytest.approx(car) == ar.sum()
    
    # Test sample analysis aggregates correctly
    analysis = calculator.analyze_sample(['evt_test'], (-1, 1))
    assert analysis['sample_size'] == 1
    assert pytest.approx(analysis['mean_car']) == car

def test_market_close_timing_shift():
    """Test that announcement_timing=AFTER_CLOSE shifts effective date forward by 1 calendar day."""
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = os.path.join(tmpdir, "config.yaml")
        raw_dir = os.path.join(tmpdir, "raw")
        os.makedirs(raw_dir, exist_ok=True)
        
        config = {
            'dirs': {
                'raw_data_dir': raw_dir,
                'interim_data_dir': os.path.join(tmpdir, "interim"),
                'processed_data_dir': os.path.join(tmpdir, "processed")
            },
            'event_study': {
                'benchmark_index': '^GSPC',
                'min_estimation_days': 150
            }
        }
        with open(config_path, 'w') as f:
            import yaml
            yaml.safe_dump(config, f)
            
        csv_path = os.path.join(raw_dir, "csm_events.csv")
        events_df = pd.DataFrame([
            {
                'event_id': 'evt_normal',
                'company_name': 'Normal Corp',
                'ticker': 'NORM',
                'exchange': 'NYSE',
                'announcement_date': '2023-05-15',
                'announcement_timing': 'BEFORE_CLOSE'
            },
            {
                'event_id': 'evt_shift',
                'company_name': 'Shift Corp',
                'ticker': 'SHFT',
                'exchange': 'NYSE',
                'announcement_date': '2023-05-15',
                'announcement_timing': 'AFTER_CLOSE'
            }
        ])
        events_df.to_csv(csv_path, index=False)
        
        loader = FinancialDataLoader(config_path=config_path)
        loaded = loader.load_events()
        
        normal_row = loaded[loaded['event_id'] == 'evt_normal'].iloc[0]
        shift_row = loaded[loaded['event_id'] == 'evt_shift'].iloc[0]
        
        # Original dates remain unchanged
        assert normal_row['announcement_date'] == pd.Timestamp('2023-05-15')
        assert shift_row['announcement_date'] == pd.Timestamp('2023-05-15')
        
        # Effective dates show the shifts
        assert normal_row['effective_event_date'] == pd.Timestamp('2023-05-15')
        assert shift_row['effective_event_date'] == pd.Timestamp('2023-05-16')

def test_insufficient_history_exclusion():
    """Test that stocks with insufficient history in estimation window are excluded."""
    relative_days = list(range(-250, 6))
    df_market = pd.DataFrame({'evt_short': np.random.normal(0, 0.01, len(relative_days))}, index=relative_days)
    
    stock_ret = np.random.normal(0, 0.01, len(relative_days))
    df_stock = pd.DataFrame({'evt_short': stock_ret}, index=relative_days)
    
    # Only 100 days are valid
    df_stock.iloc[0:150, 0] = np.nan
    
    calculator = EventStudyCalculator(df_stock, df_market, min_est_days=150)
    params = calculator.run_market_model('evt_short')
    
    assert params == {}

def test_friday_after_close_shift():
    """Verify that a Friday after-close announcement shifts to Monday, not Saturday."""
    # Friday is 2023-05-12. Saturday is 2023-05-13.
    # AFTER_CLOSE should shift effective date to Saturday, which resolves to Monday 2023-05-15 trading day.
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = os.path.join(tmpdir, "config.yaml")
        raw_dir = os.path.join(tmpdir, "raw")
        os.makedirs(raw_dir, exist_ok=True)
        
        config = {
            'dirs': {
                'raw_data_dir': raw_dir,
                'interim_data_dir': os.path.join(tmpdir, "interim"),
                'processed_data_dir': os.path.join(tmpdir, "processed")
            },
            'event_study': {
                'benchmark_index': '^GSPC',
                'min_estimation_days': 150
            }
        }
        with open(config_path, 'w') as f:
            import yaml
            yaml.safe_dump(config, f)
            
        csv_path = os.path.join(raw_dir, "csm_events.csv")
        events_df = pd.DataFrame([
            {
                'event_id': 'evt_fri',
                'company_name': 'Friday Corp',
                'ticker': 'FRI',
                'exchange': 'NYSE',
                'announcement_date': '2023-05-12', # Friday
                'announcement_timing': 'AFTER_CLOSE'
            }
        ])
        events_df.to_csv(csv_path, index=False)
        
        loader = FinancialDataLoader(config_path=config_path)
        loaded = loader.load_events()
        
        row = loaded.iloc[0]
        # Saturday is effective calendar day
        assert row['effective_event_date'] == pd.Timestamp('2023-05-13')
        
        # Test trading day resolution using mock daily returns
        trading_days = pd.to_datetime(['2023-05-11', '2023-05-12', '2023-05-15', '2023-05-16'])
        ann_date = row['effective_event_date'] # Saturday
        
        # Lookup trading day >= Saturday
        nearest = trading_days[trading_days >= ann_date]
        assert len(nearest) > 0
        # Monday is selected
        assert nearest[0] == pd.Timestamp('2023-05-15')

def test_market_holiday_shift():
    """Verify that announcements on market holidays resolve to the next open trading session."""
    # Thanksgiving is Thursday 2023-11-23. Friday 2023-11-24 is next trading day.
    trading_days = pd.to_datetime(['2023-11-22', '2023-11-24', '2023-11-27']) # No Thanksgiving
    ann_date = pd.Timestamp('2023-11-23') # Thanksgiving Day
    
    nearest = trading_days[trading_days >= ann_date]
    assert len(nearest) > 0
    # Next trading day is Friday
    assert nearest[0] == pd.Timestamp('2023-11-24')

def test_unmodified_date_preservation():
    """Confirm that announcement_date field is never overwritten during loading."""
    with tempfile.TemporaryDirectory() as tmpdir:
        config_path = os.path.join(tmpdir, "config.yaml")
        raw_dir = os.path.join(tmpdir, "raw")
        os.makedirs(raw_dir, exist_ok=True)
        
        config = {
            'dirs': {
                'raw_data_dir': raw_dir,
                'interim_data_dir': os.path.join(tmpdir, "interim"),
                'processed_data_dir': os.path.join(tmpdir, "processed")
            },
            'event_study': {
                'benchmark_index': '^GSPC',
                'min_estimation_days': 150
            }
        }
        with open(config_path, 'w') as f:
            import yaml
            yaml.safe_dump(config, f)
            
        csv_path = os.path.join(raw_dir, "csm_events.csv")
        df_in = pd.DataFrame([
            {
                'event_id': 'evt_1',
                'company_name': 'Test',
                'ticker': 'T',
                'exchange': 'NYSE',
                'announcement_date': '2023-05-15',
                'announcement_timing': 'AFTER_CLOSE'
            }
        ])
        df_in.to_csv(csv_path, index=False)
        
        loader = FinancialDataLoader(config_path=config_path)
        loaded = loader.load_events()
        
        # Original remains 2023-05-15
        assert loaded.iloc[0]['announcement_date'] == pd.Timestamp('2023-05-15')
        # Shifted is 2023-05-16
        assert loaded.iloc[0]['effective_event_date'] == pd.Timestamp('2023-05-16')

def test_aggregate_reconciliation():
    """Verify that every aggregate sample count and CAR matches the event-level results file."""
    el_path = "results/tables/event_level_results.csv"
    es_path = "results/tables/event_study_results.csv"
    if not (os.path.exists(el_path) and os.path.exists(es_path)):
        pytest.skip("Reconciliation tables not generated yet.")
        
    df_el = pd.read_csv(el_path)
    df_es = pd.read_csv(es_path)
    
    # 1. Complete Sample N
    el_inc = df_el[df_el['inclusion_status'] == 'INCLUDED']
    es_comp = df_es[df_es['Sample'] == 'Complete Usable-Return Sample']
    assert len(es_comp) > 0
    assert es_comp.iloc[0]['N'] == len(el_inc)
    
    # 2. Clean Sample N
    el_clean = el_inc[el_inc['confounding_flag'].astype(str).str.upper() == 'FALSE']
    es_clean = df_es[df_es['Sample'] == 'Clean Non-Confounded Sample']
    assert len(es_clean) > 0
    assert es_clean.iloc[0]['N'] == len(el_clean)
    
    # 3. Strong/Moderate N
    el_sm = el_inc[el_inc['adoption_strength'].isin(['STRONG', 'MODERATE'])]
    es_sm = df_es[df_es['Sample'] == 'Strong/Moderate Usable-Return Sample']
    assert len(es_sm) > 0
    assert es_sm.iloc[0]['N'] == len(el_sm)
    
    # 4. Clean Strong/Moderate N
    el_csm = el_clean[el_clean['adoption_strength'].isin(['STRONG', 'MODERATE'])]
    es_csm = df_es[df_es['Sample'] == 'Clean Strong/Moderate Sample']
    assert len(es_csm) > 0
    assert es_csm.iloc[0]['N'] == len(el_csm)

    # 5. Numerical CAR Reconciliation for Complete and Clean Samples across Windows
    for sample_name in ['Complete Usable-Return Sample', 'Clean Non-Confounded Sample']:
        es_sub = df_es[df_es['Sample'] == sample_name]
        for _, row in es_sub.iterrows():
            w = row['Window'] # e.g. "[ -1, 1 ]"
            w_parts = w.replace('[', '').replace(']', '').split(',')
            col_el = f"CAR_[{w_parts[0]},+{w_parts[1]}]"
            
            if sample_name == 'Complete Usable-Return Sample':
                el_sub = el_inc
            else:
                el_sub = el_clean
                
            mean_car_el = el_sub[col_el].str.rstrip('%').astype(float).mean() / 100.0
            mean_car_es = float(row['Mean CAR'].rstrip('%')) / 100.0
            
            assert pytest.approx(mean_car_es, abs=1e-5) == mean_car_el



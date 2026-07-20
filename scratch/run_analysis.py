import os
import sys
import pandas as pd
import numpy as np
import yaml
import logging

# Add src to path
sys.path.append(os.path.abspath('src'))
from event_study.calculator import EventStudyCalculator
from data.data_loader import FinancialDataLoader
from visualization.plots import plot_car_event_study

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def get_trading_date(ticker, target_date):
    """Downloads a small window around the target date to find the actual trading day t=0."""
    import yfinance as yf
    try:
        stock = yf.Ticker(ticker)
        start = (target_date - pd.Timedelta(days=4)).strftime('%Y-%m-%d')
        end = (target_date + pd.Timedelta(days=7)).strftime('%Y-%m-%d')
        hist = stock.history(start=start, end=end, auto_adjust=True)
        if not hist.empty:
            if hist.index.tz is not None:
                hist.index = hist.index.tz_localize(None)
            trading_days = hist.index[hist.index >= target_date]
            if len(trading_days) > 0:
                return trading_days[0].strftime('%Y-%m-%d')
    except Exception as e:
        logger.debug(f"Error finding trading date for {ticker}: {str(e)}")
    return target_date.strftime('%Y-%m-%d')

def main():
    with open("config/config.yaml", "r") as f:
        config = yaml.safe_load(f)
        
    raw_dir = config['dirs']['raw_data_dir']
    interim_dir = config['dirs']['interim_data_dir']
    processed_dir = config['dirs']['processed_data_dir']
    tables_dir = config['dirs']['tables_dir']
    figures_dir = config['dirs']['figures_dir']
    
    os.makedirs(processed_dir, exist_ok=True)
    os.makedirs(tables_dir, exist_ok=True)
    os.makedirs(figures_dir, exist_ok=True)
    
    logger.info("--- Starting Event Study Stage ---")
    stock_rets_path = os.path.join(interim_dir, "stock_returns.csv")
    market_rets_path = os.path.join(interim_dir, "market_returns.csv")
    
    if not (os.path.exists(stock_rets_path) and os.path.exists(market_rets_path)):
        logger.error("Returns cache not found. Please run scratch/download_and_cache.py first.")
        return
        
    df_stock = pd.read_csv(stock_rets_path, index_col=0)
    df_market = pd.read_csv(market_rets_path, index_col=0)
    
    loader = FinancialDataLoader()
    events_df = loader.load_events()
    
    calculator = EventStudyCalculator(df_stock, df_market, min_est_days=150)
    
    # ----------------------------------------------------
    # Generate Event-Level Results Table
    # ----------------------------------------------------
    event_level_rows = []
    all_returns_cols = df_stock.columns.tolist()
    
    for _, row in events_df.iterrows():
        ev_id = row['event_id']
        ticker = row['ticker']
        ann_date = row['announcement_date']
        timing = row['announcement_timing']
        eff_date_cal = row['effective_event_date']
        strength = row['adoption_strength']
        conf_flag = row['confounding_flag']
        
        has_returns = ev_id in all_returns_cols
        
        # Determine effective trading day
        eff_trading_day = "NA"
        if has_returns:
            eff_trading_day = get_trading_date(ticker, pd.Timestamp(eff_date_cal))
            
        # Determine inclusion and reason
        inc_status = "EXCLUDED"
        ex_reason = "None"
        
        if not has_returns:
            if ticker in ["SPLK", "ZEN", "ZUO"]:
                ex_reason = "Delisted ticker"
            elif ticker == "AMPL":
                ex_reason = "Insufficient estimation window history"
            else:
                ex_reason = "No return data found"
        else:
            inc_status = "INCLUDED"
            
        # Calculate OLS model and CARs if included
        car_1 = "NA"
        car_3 = "NA"
        car_5 = "NA"
        
        if inc_status == "INCLUDED":
            params = calculator.run_market_model(ev_id)
            if params:
                _, c1, _ = calculator.calculate_ar_car(ev_id, (-1, 1), params)
                _, c3, _ = calculator.calculate_ar_car(ev_id, (-3, 3), params)
                _, c5, _ = calculator.calculate_ar_car(ev_id, (-5, 5), params)
                
                car_1 = f"{c1:.4%}"
                car_3 = f"{c3:.4%}"
                car_5 = f"{c5:.4%}"
            else:
                inc_status = "EXCLUDED"
                ex_reason = "Insufficient estimation window history after alignment"
                
        event_level_rows.append({
            'event_id': ev_id,
            'company_name': row['company_name'],
            'ticker': ticker,
            'announcement_date': ann_date.strftime('%Y-%m-%d'),
            'announcement_timing': timing,
            'effective_event_date': eff_trading_day,
            'adoption_strength': strength,
            'confounding_flag': str(conf_flag).upper(),
            'return_data_available': str(has_returns).upper(),
            'inclusion_status': inc_status,
            'exclusion_reason': ex_reason,
            'CAR_[-1,+1]': car_1,
            'CAR_[-3,+3]': car_3,
            'CAR_[-5,+5]': car_5
        })
        
    df_event_level = pd.DataFrame(event_level_rows)
    event_level_path = os.path.join(tables_dir, "event_level_results.csv")
    df_event_level.to_csv(event_level_path, index=False)
    logger.info(f"Saved event-level results to {event_level_path}")
    
    # ----------------------------------------------------
    # Run Aggregate Event Studies
    # ----------------------------------------------------
    # Define sample lists based strictly on event_level_results inclusion
    included_events = df_event_level[df_event_level['inclusion_status'] == 'INCLUDED']
    
    complete_sample = included_events['event_id'].tolist()
    clean_sample = included_events[included_events['confounding_flag'] == 'FALSE']['event_id'].tolist()
    strong_mod_sample = included_events[included_events['adoption_strength'].isin(['STRONG', 'MODERATE'])]['event_id'].tolist()
    clean_strong_mod_sample = included_events[
        (included_events['confounding_flag'] == 'FALSE') & 
        (included_events['adoption_strength'].isin(['STRONG', 'MODERATE']))
    ]['event_id'].tolist()
    
    # Build sensitivity shift dictionary: shift +1 day only for UNKNOWN timing
    sensitivity_shift_dict = {}
    for _, row in df_event_level.iterrows():
        ev_id = row['event_id']
        timing = row['announcement_timing']
        sensitivity_shift_dict[ev_id] = 1 if timing == 'UNKNOWN' else 0
        
    samples = {
        'Complete Usable-Return Sample': complete_sample,
        'Clean Non-Confounded Sample': clean_sample,
        'Strong/Moderate Usable-Return Sample': strong_mod_sample,
        'Clean Strong/Moderate Sample': clean_strong_mod_sample,
        'Sensitivity (Shift UNKNOWN +1 Day)': complete_sample
    }
    
    windows = [(-1, 1), (-3, 3), (-5, 5)]
    aggregate_rows = []
    
    for sample_name, event_ids in samples.items():
        use_shift = sensitivity_shift_dict if "Sensitivity" in sample_name else None
        
        for w in windows:
            w_name = f"[{w[0]},{w[1]}]"
            res = calculator.analyze_sample(event_ids, w, shift_dict=use_shift)
            
            if "mean_car" in res:
                aggregate_rows.append({
                    'Sample': sample_name,
                    'Window': w_name,
                    'N': res['sample_size'],
                    'Mean CAR': f"{res['mean_car']:.4%}",
                    'Median CAR': f"{res['median_car']:.4%}",
                    '% Positive': f"{res['pct_positive']:.1%}",
                    'Patell Z': f"{res['patell_z']:.3f}",
                    'Patell p-val': f"{res['patell_p']:.4f}",
                    'BMP Z': f"{res['bmp_z']:.3f}",
                    'BMP p-val': f"{res['bmp_p']:.4f}",
                    'Wilcoxon p-val': f"{res['wilcoxon_p']:.4f}" if not np.isnan(res['wilcoxon_p']) else 'N/A'
                })
                
                # Plot CAR for clean sample window [-1, +1]
                if sample_name == 'Clean Non-Confounded Sample' and w == (-1, 1):
                    daily_cars_matrix = []
                    for ev in event_ids:
                        params = calculator.run_market_model(ev)
                        if params:
                            _, _, sar = calculator.calculate_ar_car(ev, w, params)
                            daily_cars_matrix.append(sar.cumsum().values)
                    
                    if daily_cars_matrix:
                        daily_cars_matrix = np.array(daily_cars_matrix)
                        mean_car_series = pd.Series(np.mean(daily_cars_matrix, axis=0), index=[-1, 0, 1])
                        std_err_series = pd.Series(np.std(daily_cars_matrix, axis=0, ddof=1) / np.sqrt(len(event_ids)), index=[-1, 0, 1])
                        plot_car_event_study(mean_car_series, std_err_series, "[-1, +1]", 
                                             os.path.join(figures_dir, "car_plot_[-1,1].png"))
                                             
    df_aggregates = pd.DataFrame(aggregate_rows)
    aggregates_path = os.path.join(tables_dir, "event_study_results.csv")
    df_aggregates.to_csv(aggregates_path, index=False)
    logger.info(f"Saved aggregated event study results to {aggregates_path}")
    
    # ----------------------------------------------------
    # Scientific Reconciliation Check (Mandatory Verification)
    # ----------------------------------------------------
    logger.info("--- Econometric Reconciliation Check ---")
    for sample_name, event_ids in samples.items():
        expected_n = len(event_ids)
        actual_n = df_aggregates[df_aggregates['Sample'] == sample_name]['N'].iloc[0] if not df_aggregates[df_aggregates['Sample'] == sample_name].empty else 0
        assert expected_n == actual_n, f"Reconciliation Mismatch for {sample_name}: Expected N={expected_n}, pipeline reported N={actual_n}"
        logger.info(f"Reconciled {sample_name} successfully: N = {actual_n} matches event-level count.")
        
    logger.info("--- Causal Panel Matching & DiD Stage (Proposed Methodology) ---")
    logger.info("Long-term causal analysis is presented as a proposed research methodology for the PhD project.")
    logger.info("Historical data limitations on standard free APIs (truncation of quarterly reports) prevent the creation of a valid 2018-2022 panel. Access to CRSP/Compustat is proposed for the full dissertation.")
    
    # Remove any leftover invalid files if they exist to clean the repository
    for path in [
        os.path.join(processed_dir, "firm_financial_panel.csv"),
        os.path.join(processed_dir, "matched_pairs.csv"),
        os.path.join(tables_dir, "did_results.csv"),
        os.path.join(tables_dir, "placebo_results.csv"),
        os.path.join(figures_dir, "parallel_trends_operating_margin.png")
    ]:
        if os.path.exists(path):
            try:
                os.remove(path)
                logger.info(f"Cleaned up invalid file: {path}")
            except Exception as e:
                logger.warning(f"Could not remove {path}: {str(e)}")

    logger.info("--- Econometric Analysis Execution Complete! ---")

if __name__ == "__main__":
    main()

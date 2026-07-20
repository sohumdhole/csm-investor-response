import os
import pandas as pd
import numpy as np
import yfinance as yf
import yaml
from typing import Dict, List, Tuple, Optional
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class FinancialDataLoader:
    """
    Handles downloading, cleaning, and caching financial data (stock returns, 
    market returns, quarterly balance sheets, and income statements) from Yahoo Finance.
    """
    def __init__(self, config_path: str = "config/config.yaml"):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
            
        self.raw_dir = self.config['dirs']['raw_data_dir']
        self.interim_dir = self.config['dirs']['interim_data_dir']
        self.processed_dir = self.config['dirs']['processed_data_dir']
        self.benchmark_index = self.config['event_study']['benchmark_index']
        self.min_estimation_days = self.config['event_study']['min_estimation_days']
        
        # Ensure directories exist
        os.makedirs(self.raw_dir, exist_ok=True)
        os.makedirs(self.interim_dir, exist_ok=True)
        os.makedirs(self.processed_dir, exist_ok=True)

    def load_events(self, filename: str = "csm_events.csv") -> pd.DataFrame:
        """Loads verified CSM events from raw data directory."""
        path = os.path.join(self.raw_dir, filename)
        if not os.path.exists(path):
            raise FileNotFoundError(f"Verified event file not found at {path}")
        df = pd.read_csv(path)
        df['announcement_date'] = pd.to_datetime(df['announcement_date'])
        
        # Initialize effective_event_date. Never overwrite original announcement_date.
        df['effective_event_date'] = df['announcement_date']
        
        # Shift effective_event_date to next calendar day if announced after market close
        for idx, row in df.iterrows():
            timing = str(row.get('announcement_timing', 'UNKNOWN')).strip().upper()
            if timing == 'AFTER_CLOSE':
                orig_date = df.at[idx, 'announcement_date']
                shifted = orig_date + pd.Timedelta(days=1)
                df.at[idx, 'effective_event_date'] = shifted
                logger.info(f"Shifted effective date for after-market-close event {row.get('event_id')} from {orig_date.strftime('%Y-%m-%d')} to {shifted.strftime('%Y-%m-%d')}")
                
        return df

    def fetch_daily_returns(self, ticker: str, start_date: str, end_date: str) -> pd.Series:
        """Fetches daily stock returns (percentage change of Adjusted Close)."""
        logger.info(f"Fetching returns for {ticker} from {start_date} to {end_date}")
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(start=start_date, end=end_date, auto_adjust=True)
            if hist.empty:
                logger.warning(f"No return data found for {ticker}")
                return pd.Series(dtype='float64')
            
            # Use Adjusted Close (Close from history is adjusted for dividends and splits)
            returns = hist['Close'].pct_change().dropna()
            returns.name = ticker
            return returns
        except Exception as e:
            logger.error(f"Error fetching daily returns for {ticker}: {str(e)}")
            return pd.Series(dtype='float64')

    def fetch_market_returns(self, start_date: str, end_date: str) -> pd.Series:
        """Fetches daily market returns for the benchmark index (default: S&P 500)."""
        return self.fetch_daily_returns(self.benchmark_index, start_date, end_date)

    def fetch_quarterly_financials(self, ticker: str) -> pd.DataFrame:
        """
        Downloads historical quarterly financials (Revenue, EBIT, Assets, Liabilities, S&M)
        for a given ticker and returns a structured DataFrame.
        """
        logger.info(f"Fetching quarterly financials for {ticker}")
        try:
            stock = yf.Ticker(ticker)
            
            # Fetch quarterly financials and balance sheet
            fin = stock.quarterly_financials
            bs = stock.quarterly_balance_sheet
            
            if fin.empty or bs.empty:
                logger.warning(f"No quarterly financials or balance sheet found for {ticker}")
                return pd.DataFrame()
            
            # Transpose so dates are rows
            fin_t = fin.T
            bs_t = bs.T
            
            # Map required fields (names may vary slightly in yfinance across tickers)
            def find_col(df: pd.DataFrame, keys: List[str]) -> Optional[pd.Series]:
                for k in keys:
                    # Match case-insensitive and substring
                    matches = [c for c in df.columns if k.lower() in str(c).lower()]
                    if matches:
                        return df[matches[0]]
                return None

            revenue = find_col(fin_t, ["Total Revenue", "Revenue"])
            ebit = find_col(fin_t, ["Operating Income", "EBIT", "Ebit"])
            s_m = find_col(fin_t, ["selling and marketing", "selling general", "sga", "sg&a"])
            
            assets = find_col(bs_t, ["Total Assets", "Assets"])
            liabilities = find_col(bs_t, ["Total Liabilities Net Minor Interest", "Total Liabilities", "Liabilities"])
            
            # Retrieve shares outstanding and close prices to compute historical market cap
            shares = find_col(fin_t, ["Basic Average Shares", "Diluted Average Shares"])
            market_cap = None
            if shares is not None and not fin_t.empty:
                try:
                    start_p = fin_t.index.min().strftime('%Y-%m-%d')
                    end_p = (fin_t.index.max() + pd.Timedelta(days=7)).strftime('%Y-%m-%d')
                    hist_prices = stock.history(start=start_p, end=end_p, auto_adjust=True)
                    if not hist_prices.empty:
                        # Convert price index to timezone-naive
                        if hist_prices.index.tz is not None:
                            hist_prices.index = hist_prices.index.tz_localize(None)
                        
                        close_prices = []
                        for q_date in fin_t.index:
                            # Align with closest prior trading day
                            avail = hist_prices.index[hist_prices.index <= q_date]
                            if len(avail) > 0:
                                close_prices.append(hist_prices.loc[avail[-1], 'Close'])
                            else:
                                avail_f = hist_prices.index[hist_prices.index >= q_date]
                                if len(avail_f) > 0:
                                    close_prices.append(hist_prices.loc[avail_f[0], 'Close'])
                                else:
                                    close_prices.append(np.nan)
                        
                        market_cap = shares * pd.Series(close_prices, index=fin_t.index)
                except Exception as e:
                    logger.error(f"Error calculating market cap for {ticker}: {str(e)}")
            
            # Combine
            data = {}
            if revenue is not None: data['revenue'] = revenue
            if ebit is not None: data['operating_income'] = ebit
            if s_m is not None: data['sales_marketing_exp'] = s_m
            if assets is not None: data['total_assets'] = assets
            if liabilities is not None: data['total_liabilities'] = liabilities
            if market_cap is not None: data['market_cap'] = market_cap
            
            df_fin = pd.DataFrame(data)
            df_fin.index = pd.to_datetime(df_fin.index)
            df_fin['fiscal_year'] = df_fin.index.year
            df_fin['fiscal_quarter'] = df_fin.index.quarter
            df_fin['ticker'] = ticker
            
            return df_fin.sort_index()
        except Exception as e:
            logger.error(f"Error fetching quarterly financials for {ticker}: {str(e)}")
            return pd.DataFrame()

    def build_event_returns(self, events_df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """
        For each event, downloads stock returns and market returns for estimation and event windows.
        Returns two DataFrames:
          1. stock_returns: Columns are event_ids, rows are trading days.
          2. market_returns: Columns are event_ids, rows are trading days.
        """
        stock_rets_dict = {}
        market_rets_dict = {}
        
        # We need daily returns over the max estimation + event window: [-250, +5] trading days.
        # Since calendar days do not equal trading days, we download calendar dates 
        # roughly 380 calendar days prior to event_date and 10 days after.
        for idx, row in events_df.iterrows():
            event_id = row['event_id']
            ticker = row['ticker']
            ann_date = row['effective_event_date']
            
            # Calculate calendar start and end dates
            start_cal = (ann_date - pd.Timedelta(days=380)).strftime('%Y-%m-%d')
            end_cal = (ann_date + pd.Timedelta(days=15)).strftime('%Y-%m-%d')
            
            # Fetch returns
            stock_ret = self.fetch_daily_returns(ticker, start_cal, end_cal)
            market_ret = self.fetch_market_returns(start_cal, end_cal)
            
            if not stock_ret.empty and not market_ret.empty:
                # Align both series on the same trading dates
                aligned = pd.concat([stock_ret, market_ret], axis=1).dropna()
                if aligned.index.tz is not None:
                    aligned.index = aligned.index.tz_localize(None)
                aligned.columns = [ticker, 'market']
                
                # Check trading days around announcement
                if ann_date in aligned.index:
                    event_idx = aligned.index.get_loc(ann_date)
                else:
                    # Find nearest trading day after announcement
                    nearest = aligned.index[aligned.index >= ann_date]
                    if len(nearest) == 0:
                        logger.warning(f"No trading days found after announcement date {ann_date} for {ticker}")
                        continue
                    event_idx = aligned.index.get_loc(nearest[0])
                
                # Extract event relative returns
                # We need from -250 trading days to +6 trading days
                start_rel_idx = event_idx - 250
                end_rel_idx = event_idx + 6
                
                if start_rel_idx >= 0 and end_rel_idx < len(aligned):
                    window_data = aligned.iloc[start_rel_idx:end_rel_idx + 1]
                    # Index as integer relative days: -250 to 6
                    rel_index = list(range(-250, 7))
                    
                    stock_rets_dict[event_id] = pd.Series(window_data[ticker].values, index=rel_index)
                    market_rets_dict[event_id] = pd.Series(window_data['market'].values, index=rel_index)
                    logger.info(f"Successfully processed returns for {event_id} ({ticker})")
                else:
                    logger.warning(f"Insufficient historical trading days for {ticker} around {ann_date}. Available: {len(aligned)}")
                    
        df_stock = pd.DataFrame(stock_rets_dict)
        df_market = pd.DataFrame(market_rets_dict)
        
        return df_stock, df_market

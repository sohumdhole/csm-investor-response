import os
import sys
import pandas as pd
import numpy as np
import yfinance as yf
import yaml
import logging

# Add src to path
sys.path.append(os.path.abspath('src'))
from data.data_loader import FinancialDataLoader

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def main():
    logger.info("Initializing FinancialDataLoader...")
    loader = FinancialDataLoader()
    
    # 1. Load verified events
    events_df = loader.load_events()
    logger.info(f"Loaded {len(events_df)} verified CSM events.")
    
    # 2. Download daily returns and market returns for event study
    logger.info("Downloading daily stock and market returns...")
    df_stock, df_market = loader.build_event_returns(events_df)
    
    # Save returns to interim directory
    stock_path = os.path.join(loader.interim_dir, "stock_returns.csv")
    market_path = os.path.join(loader.interim_dir, "market_returns.csv")
    df_stock.to_csv(stock_path)
    df_market.to_csv(market_path)
    logger.info(f"Saved stock returns to {stock_path}")
    logger.info(f"Saved market returns to {market_path}")
    
    # 3. Compile quarterly panel for adopters and controls
    adopter_tickers = events_df['ticker'].unique().tolist()
    
    # Peer control pool: 20 publicly traded software/service companies
    control_tickers = [
        "ADBE", "ADSK", "ANSS", "CHKP", "DDOG", 
        "DBX", "FFIV", "FTNT", "GDDY", "MDB", 
        "NET", "NTAP", "OKTA", "PANW", "PAYC", 
        "PCTY", "RNG", "TEAM", "VRSN", "ZM"
    ]
    
    all_tickers = list(set(adopter_tickers + control_tickers))
    logger.info(f"Compiling quarterly financials panel for {len(all_tickers)} firms...")
    
    financials_list = []
    for ticker in all_tickers:
        df_fin = loader.fetch_quarterly_financials(ticker)
        if not df_fin.empty:
            financials_list.append(df_fin)
            logger.info(f"Successfully retrieved financials for {ticker}")
        else:
            logger.warning(f"No financials retrieved for {ticker}")
            
    if financials_list:
        panel_df = pd.concat(financials_list)
        
        # Save raw financials to raw directory
        raw_fin_path = os.path.join(loader.raw_dir, "quarterly_raw_financials.csv")
        panel_df.to_csv(raw_fin_path)
        logger.info(f"Saved raw quarterly panel financials to {raw_fin_path}")
    else:
        logger.error("No quarterly financials could be downloaded.")

if __name__ == "__main__":
    main()

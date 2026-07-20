import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import NearestNeighbors
from typing import Dict, List, Tuple, Any
import logging

logger = logging.getLogger(__name__)

class CausalMatcher:
    """
    Performs matching (Propensity Score Matching or Coarsened Exact Matching)
    to pair treated (CSM adopting) firms with untreated control firms 
    based strictly on pre-treatment financial covariates.
    """
    def __init__(self, panel_df: pd.DataFrame, events_df: pd.DataFrame):
        """
        Args:
            panel_df: DataFrame containing quarterly financial panel observations.
                      Must have columns: ['ticker', 'fiscal_year', 'fiscal_quarter', 
                      'revenue', 'operating_income', 'total_assets', 'total_liabilities',
                      'sales_marketing_exp', 'market_cap']
            events_df: DataFrame containing verified events with 'ticker' and 'announcement_date'.
        """
        self.panel_df = panel_df.copy()
        self.events_df = events_df.copy()
        self._prepare_panel_variables()

    def _prepare_panel_variables(self):
        """Computes financial ratios and derived panel variables."""
        # Aligns dates and indices
        self.panel_df['year_quarter'] = (
            self.panel_df['fiscal_year'].astype(str) + "Q" + 
            self.panel_df['fiscal_quarter'].astype(str)
        )
        
        # Sort values
        self.panel_df = self.panel_df.sort_values(['ticker', 'fiscal_year', 'fiscal_quarter'])
        
        # Derived variables
        self.panel_df['firm_size'] = np.log(self.panel_df['total_assets'])
        self.panel_df['operating_margin'] = self.panel_df['operating_income'] / self.panel_df['revenue']
        
        # Revenue growth (quarter-over-quarter)
        self.panel_df['revenue_growth'] = self.panel_df.groupby('ticker')['revenue'].pct_change(fill_method=None)
        
        # Leverage
        self.panel_df['leverage'] = self.panel_df['total_liabilities'] / self.panel_df['total_assets']
        
        # Sales efficiency
        self.panel_df['sales_efficiency'] = self.panel_df['revenue'] / self.panel_df['sales_marketing_exp']
        
        # Tobin's Q
        self.panel_df['tobins_q'] = (
            (self.panel_df['market_cap'] + self.panel_df['total_liabilities']) / 
            self.panel_df['total_assets']
        )
        
        # Market-to-book ratio
        book_value = self.panel_df['total_assets'] - self.panel_df['total_liabilities']
        self.panel_df['market_to_book'] = self.panel_df['market_cap'] / book_value
        
        # Replace infs with nan
        self.panel_df.replace([np.inf, -np.inf], np.nan, inplace=True)

    def extract_pre_treatment_covariates(self, ticker: str, adoption_date, num_quarters: int = 4) -> Dict[str, float]:
        """
        Calculates the mean of matching covariates over the `num_quarters` quarters 
        prior to the adoption date.
        """
        adoption_date = pd.to_datetime(adoption_date)
        # Get financial reports prior to adoption_date
        # Parse year-quarter of adoption
        # We look at historical records where date is strictly less than adoption_date
        # To simulate this, we assume yfinance timestamps reflect reporting dates.
        firm_history = self.panel_df[self.panel_df['ticker'] == ticker]
        
        # If no panel history, return empty
        if firm_history.empty:
            return {}
            
        # We sort by fiscal date
        firm_history = firm_history.sort_values('year_quarter')
        
        # Determine the quarter of treatment
        # We find the latest quarterly record that is prior to the adoption date
        # (Assuming quarterly files are indexed by calendar quarter end dates)
        # For simplicity, we filter records where fiscal_year/quarter is before event date
        adoption_year = adoption_date.year
        adoption_q = (adoption_date.month - 1) // 3 + 1
        
        pre_treatment = firm_history[
            (firm_history['fiscal_year'] < adoption_year) | 
            ((firm_history['fiscal_year'] == adoption_year) & (firm_history['fiscal_quarter'] < adoption_q))
        ]
        
        if len(pre_treatment) < num_quarters:
            # Fall back to all available pre-treatment quarters if not enough
            pre_treatment_window = pre_treatment
        else:
            pre_treatment_window = pre_treatment.tail(num_quarters)
            
        if pre_treatment_window.empty:
            return {}
            
        covs = {
            'firm_size': pre_treatment_window['firm_size'].mean(),
            'operating_margin': pre_treatment_window['operating_margin'].mean(),
            'revenue_growth': pre_treatment_window['revenue_growth'].mean(),
            'leverage': pre_treatment_window['leverage'].mean(),
            'tobins_q': pre_treatment_window['tobins_q'].mean()
        }
                    
        return covs
        
    def perform_nearest_neighbor_matching(self, num_quarters: int = 4) -> pd.DataFrame:
        """
        Runs a proposed 1-to-1 Nearest-Neighbour Matching design:
        1. Calculates strictly pre-treatment covariates for treated firms.
        2. Aligns calendar dates to compute corresponding pre-treatment covariates for control pool firms.
        3. Excludes observations with missing matching covariates (no arbitrary imputation).
        4. Standardizes covariates based on the combined sample of eligible treated and control firms.
        5. Computes Mahalanobis distance using the pseudoinverse covariance matrix of the combined standardized sample.
        6. Matches each treated firm with the nearest control neighbor (without replacement).
        7. Returns matched pairs along with calculated matching distances.
        Note: This represents a proposed methodological specification for future PhD work, not a completed empirical finding.
        """
        treated_tickers = self.events_df['ticker'].unique()
        control_pool = self.panel_df[~self.panel_df['ticker'].isin(treated_tickers)]['ticker'].unique()
        
        match_data = []
        
        for _, event in self.events_df.iterrows():
            ticker = event['ticker']
            adoption_date = event['announcement_date']
            
            # Treated firm covariates
            treated_cov = self.extract_pre_treatment_covariates(ticker, adoption_date, num_quarters)
            if not treated_cov or any(pd.isnull(v) or np.isnan(v) for v in treated_cov.values()):
                continue
                
            # For all control firms, extract their pre-treatment covariates at the same adoption time
            for c_ticker in control_pool:
                control_cov = self.extract_pre_treatment_covariates(c_ticker, adoption_date, num_quarters)
                if not control_cov or any(pd.isnull(v) or np.isnan(v) for v in control_cov.values()):
                    continue
                
                # Append control candidate
                match_data.append({
                    'ticker': c_ticker,
                    'is_treated': 0,
                    'event_id': event['event_id'],
                    'adoption_date': adoption_date,
                    **control_cov
                })
                
            # Append treated firm
            match_data.append({
                'ticker': ticker,
                'is_treated': 1,
                'event_id': event['event_id'],
                'adoption_date': adoption_date,
                **treated_cov
            })
            
        df_match = pd.DataFrame(match_data)
        if df_match.empty:
            logger.error("No valid covariate data extracted for matching.")
            return pd.DataFrame()
            
        matched_pairs = []
        used_controls = set()
        cov_cols = ['firm_size', 'operating_margin', 'revenue_growth', 'leverage']
        
        for ev_id in df_match['event_id'].unique():
            ev_subset = df_match[df_match['event_id'] == ev_id]
            treated = ev_subset[ev_subset['is_treated'] == 1]
            controls = ev_subset[(ev_subset['is_treated'] == 0) & (~ev_subset['ticker'].isin(used_controls))]
            
            # Exclude observations with missing matching covariates
            treated = treated.dropna(subset=cov_cols)
            controls = controls.dropna(subset=cov_cols)
            
            if treated.empty or controls.empty:
                continue
                
            # Standardize covariates using the combined sample of treated + eligible controls for this event
            combined_covs = pd.concat([treated[cov_cols], controls[cov_cols]], axis=0)
            scaler = StandardScaler()
            scaler.fit(combined_covs)
            
            X_treated = scaler.transform(treated[cov_cols])
            X_controls = scaler.transform(controls[cov_cols])
            X_combined = scaler.transform(combined_covs)
            
            # Compute covariance matrix from combined standardized sample
            if len(X_combined) > 1:
                cov_matrix = np.cov(X_combined, rowvar=False)
                if cov_matrix.ndim == 0:
                    cov_matrix = np.array([[cov_matrix]])
            else:
                cov_matrix = np.eye(len(cov_cols))
                
            # Use pseudoinverse for numerical stability
            cov_inv = np.linalg.pinv(cov_matrix)
            
            # Calculate Mahalanobis distance for each control candidate
            t_vec = X_treated[0]
            distances = []
            for i in range(len(X_controls)):
                diff = t_vec - X_controls[i]
                dist_sq = float(np.dot(np.dot(diff, cov_inv), diff.T))
                dist = np.sqrt(max(0.0, dist_sq))
                distances.append(dist)
                
            best_idx = int(np.argmin(distances))
            matched_dist = float(distances[best_idx])
            matched_control_ticker = controls.iloc[best_idx]['ticker']
            used_controls.add(matched_control_ticker)
            
            matched_pairs.append({
                'event_id': ev_id,
                'treated_ticker': treated.iloc[0]['ticker'],
                'control_ticker': matched_control_ticker,
                'adoption_date': treated.iloc[0]['adoption_date'],
                'matching_distance': matched_dist
            })
            logger.info(f"Matched treated {treated.iloc[0]['ticker']} with control {matched_control_ticker} for event {ev_id} (Mahalanobis distance: {matched_dist:.4f})")
            
        return pd.DataFrame(matched_pairs)

    def build_matched_panel(self, matched_pairs: pd.DataFrame) -> pd.DataFrame:
        """
        Creates a panel dataset containing only the matched treated and control firms.
        Sets treatment indicator `csm_adopted` correctly (1 for treated firms in quarters 
        after adoption_date, 0 otherwise; and strictly 0 for control firms).
        """
        panel_records = []
        
        for _, pair in matched_pairs.iterrows():
            ev_id = pair['event_id']
            t_ticker = pair['treated_ticker']
            c_ticker = pair['control_ticker']
            adopt_date = pd.to_datetime(pair['adoption_date'])
            
            # Treat year-quarter
            adopt_year = adopt_date.year
            adopt_q = (adopt_date.month - 1) // 3 + 1
            
            # 1. Fetch treated firm panel history
            t_panel = self.panel_df[self.panel_df['ticker'] == t_ticker].copy()
            t_panel['is_adopter'] = True
            t_panel['control_match_id'] = c_ticker
            t_panel['csm_adoption_date'] = adopt_date
            
            # Set treatment indicator (csm_adopted = 1 for post-adoption quarters)
            t_panel['csm_adopted'] = (
                (t_panel['fiscal_year'] > adopt_year) |
                ((t_panel['fiscal_year'] == adopt_year) & (t_panel['fiscal_quarter'] >= adopt_q))
            )
            
            # 2. Fetch control firm panel history
            c_panel = self.panel_df[self.panel_df['ticker'] == c_ticker].copy()
            c_panel['is_adopter'] = False
            c_panel['control_match_id'] = t_ticker
            c_panel['csm_adoption_date'] = adopt_date
            c_panel['csm_adopted'] = False # Controls are never treated
            
            panel_records.append(t_panel)
            panel_records.append(c_panel)
            
        if not panel_records:
            return pd.DataFrame()
            
        matched_panel = pd.concat(panel_records)
        return matched_panel

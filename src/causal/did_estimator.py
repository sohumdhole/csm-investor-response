import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.regression.linear_model import OLS
from typing import Dict, List, Tuple, Any
import logging

logger = logging.getLogger(__name__)

class DiDEstimator:
    """
    Performs Difference-in-Differences (DiD) estimation on matched panels,
    supporting TWFE (Two-Way Fixed Effects) benchmarks, event-time regressions,
    and firm-level clustered standard errors.
    """
    def __init__(self, matched_panel: pd.DataFrame):
        """
        Args:
            matched_panel: Panel DataFrame containing columns: ['ticker', 'fiscal_year', 
                           'fiscal_quarter', 'csm_adopted', 'is_adopter', 'year_quarter']
                           and outcome/control variables.
        """
        self.panel = matched_panel.copy()
        # Ensure correct types
        self.panel['csm_adopted'] = self.panel['csm_adopted'].astype(int)
        self.panel['is_adopter'] = self.panel['is_adopter'].astype(int)

    def estimate_twfe(self, outcome_var: str, control_vars: List[str] = None) -> Dict[str, Any]:
        """
        Estimates the Two-Way Fixed Effects (TWFE) DiD regression:
        Y_it = alpha_i + lambda_t + beta * csm_adopted_it + gamma * Controls_it + e_it
        with clustered standard errors at the firm (ticker) level.
        """
        if control_vars is None:
            control_vars = []
            
        # Drop rows with missing values in variables
        all_vars = [outcome_var, 'csm_adopted'] + control_vars + ['ticker', 'year_quarter']
        clean_df = self.panel[all_vars].dropna().copy()
        
        if clean_df.empty:
            logger.warning(f"No clean observations found for outcome {outcome_var}")
            return {}
            
        # Create entity (firm) and time (quarter) dummies to represent fixed effects
        # (Using pd.get_dummies to absorb fixed effects)
        firm_dummies = pd.get_dummies(clean_df['ticker'], prefix='firm', drop_first=True)
        quarter_dummies = pd.get_dummies(clean_df['year_quarter'], prefix='quarter', drop_first=True)
        
        # Prepare independent variables
        X = pd.concat([
            clean_df[['csm_adopted'] + control_vars],
            firm_dummies,
            quarter_dummies
        ], axis=1).astype(float)
        
        X = sm.add_constant(X)
        y = clean_df[outcome_var].astype(float)
        
        # Fit OLS
        model = OLS(y, X)
        
        # Apply cluster-robust standard errors at the firm level
        try:
            results = model.fit(cov_type='cluster', cov_kwds={'groups': clean_df['ticker']})
            
            # Extract treatment coefficient results
            coef = results.params['csm_adopted']
            se = results.bse['csm_adopted']
            t_val = results.tvalues['csm_adopted']
            p_val = results.pvalues['csm_adopted']
            ci_low, ci_high = results.conf_int().loc['csm_adopted']
            
            return {
                'outcome': outcome_var,
                'coef': float(coef),
                'std_err': float(se),
                't_stat': float(t_val),
                'p_value': float(p_val),
                'ci_lower': float(ci_low),
                'ci_upper': float(ci_high),
                'r_squared': float(results.rsquared),
                'n_obs': int(results.nobs),
                'n_groups': int(clean_df['ticker'].nunique()),
                'raw_results': results
            }
        except Exception as e:
            logger.error(f"Error in TWFE regression for {outcome_var}: {str(e)}")
            return {}

    def estimate_event_time(self, outcome_var: str, control_vars: List[str] = None, 
                            min_lead: int = -4, max_lag: int = 4) -> Dict[str, Any]:
        """
        Estimates event-time DiD to analyze parallel trends:
        Y_it = alpha_i + lambda_t + sum_{t=min_lead}^{max_lag} beta_t * D_it^t + Controls_it + e_it
        where relative period -1 is omitted as the baseline.
        """
        if control_vars is None:
            control_vars = []
            
        df = self.panel.copy()
        
        # Calculate relative quarter for treated firms
        # For control firms, relative quarters will be set to an placeholder or omitted
        df['rel_quarter'] = np.nan
        
        for idx, row in df.iterrows():
            if not pd.isnull(row['csm_adoption_date']):
                adopt_date = pd.to_datetime(row['csm_adoption_date'])
                adopt_year = adopt_date.year
                adopt_q = (adopt_date.month - 1) // 3 + 1
                
                # Relative quarters: (current_year - adopt_year)*4 + (current_quarter - adopt_q)
                rel_q = (row['fiscal_year'] - adopt_year) * 4 + (row['fiscal_quarter'] - adopt_q)
                df.at[idx, 'rel_quarter'] = rel_q
                
        # Clip relative quarters to leads and lags
        # Non-adopters (controls) will have rel_quarter remain NaN and thus all lead/lag dummies = 0.
        lead_lag_cols = []
        for q in range(min_lead, max_lag + 1):
            if q == -1:
                continue # Omit relative quarter -1 as base period
            col_name = f'rel_q_{q}'
            df[col_name] = ((df['rel_quarter'] == q) & (df['is_adopter'] == 1)).astype(int)
            lead_lag_cols.append(col_name)
            
        # Filter clean rows
        all_vars = [outcome_var] + lead_lag_cols + control_vars + ['ticker', 'year_quarter']
        clean_df = df[all_vars].dropna().copy()
        
        if clean_df.empty:
            logger.warning(f"No observations for event-time regression of {outcome_var}")
            return {}
            
        firm_dummies = pd.get_dummies(clean_df['ticker'], prefix='firm', drop_first=True)
        quarter_dummies = pd.get_dummies(clean_df['year_quarter'], prefix='quarter', drop_first=True)
        
        X = pd.concat([
            clean_df[lead_lag_cols + control_vars],
            firm_dummies,
            quarter_dummies
        ], axis=1).astype(float)
        
        X = sm.add_constant(X)
        y = clean_df[outcome_var].astype(float)
        
        model = OLS(y, X)
        
        try:
            results = model.fit(cov_type='cluster', cov_kwds={'groups': clean_df['ticker']})
            
            # Extract coefficients and CIs for each lead/lag
            event_time_results = []
            for col in lead_lag_cols:
                q = int(col.split('_')[-1])
                coef = results.params[col]
                se = results.bse[col]
                p_val = results.pvalues[col]
                ci_low, ci_high = results.conf_int().loc[col]
                
                event_time_results.append({
                    'relative_quarter': q,
                    'coef': float(coef),
                    'std_err': float(se),
                    'p_value': float(p_val),
                    'ci_lower': float(ci_low),
                    'ci_upper': float(ci_high)
                })
                
            # Add back relative quarter -1 as a zero point for reference
            event_time_results.append({
                'relative_quarter': -1,
                'coef': 0.0,
                'std_err': 0.0,
                'p_value': 1.0,
                'ci_lower': 0.0,
                'ci_upper': 0.0
            })
            
            # Sort results by relative quarter
            event_time_results = sorted(event_time_results, key=lambda x: x['relative_quarter'])
            
            return {
                'outcome': outcome_var,
                'estimates': event_time_results,
                'n_obs': int(results.nobs),
                'r_squared': float(results.rsquared)
            }
        except Exception as e:
            logger.error(f"Error in event-time regression for {outcome_var}: {str(e)}")
            return {}

    def run_placebo_test(self, outcome_var: str, shift_years: int = -2, 
                         control_vars: List[str] = None) -> Dict[str, Any]:
        """
        Runs a placebo test by shifting the adoption dates of treated firms backwards 
        by `shift_years` and re-estimating the TWFE regression. 
        If the causal design is valid, the placebo treatment effect should be close to zero 
        and statistically insignificant.
        """
        # Create a copy and shift dates
        placebo_df = self.panel.copy()
        
        # We only shift the treatment indicator for adopters
        for idx, row in placebo_df.iterrows():
            if row['is_adopter'] == 1 and not pd.isnull(row['csm_adoption_date']):
                orig_date = pd.to_datetime(row['csm_adoption_date'])
                # Shift date backwards
                placebo_date = orig_date + pd.DateOffset(years=shift_years)
                placebo_df.at[idx, 'csm_adoption_date'] = placebo_date
                
                # Re-calculate treatment indicator
                adopt_year = placebo_date.year
                adopt_q = (placebo_date.month - 1) // 3 + 1
                placebo_df.at[idx, 'csm_adopted'] = int(
                    (row['fiscal_year'] > adopt_year) |
                    ((row['fiscal_year'] == adopt_year) & (row['fiscal_quarter'] >= adopt_q))
                )
                
        # Run TWFE estimation on this placebo panel
        placebo_estimator = DiDEstimator(placebo_df)
        return placebo_estimator.estimate_twfe(outcome_var, control_vars)

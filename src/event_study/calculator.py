import numpy as np
import pandas as pd
from scipy import stats
from typing import Dict, List, Tuple, Any
import logging

logger = logging.getLogger(__name__)

class EventStudyCalculator:
    """
    Performs standard financial event studies using the Market Model.
    Calculates Abnormal Returns (AR), Cumulative Abnormal Returns (CAR), 
    and associated parametric and non-parametric significance tests.
    """
    def __init__(self, stock_returns: pd.DataFrame, market_returns: pd.DataFrame, min_est_days: int = 150):
        """
        Args:
            stock_returns: DataFrame with index as relative trading days (-250 to 5) 
                           and columns as event_ids.
            market_returns: DataFrame with index as relative trading days (-250 to 5)
                            and columns as event_ids.
            min_est_days: Minimum number of trading days required in the estimation window.
        """
        self.stock_returns = stock_returns
        self.market_returns = market_returns
        self.min_est_days = min_est_days
        
        # Check alignment
        if not self.stock_returns.columns.equals(self.market_returns.columns):
            raise ValueError("Stock and market returns must have the same event columns")

    def run_market_model(self, event_id: str, est_start: int = -250, est_end: int = -30, shift: int = 0) -> Dict[str, float]:
        """
        Estimates the market model (OLS) for a given event ID: R_i = alpha + beta * R_m + epsilon
        over the estimation window [est_start + shift, est_end + shift].
        """
        y = self.stock_returns.loc[est_start + shift:est_end + shift, event_id]
        x = self.market_returns.loc[est_start + shift:est_end + shift, event_id]
        
        # Drop NaNs
        valid_idx = y.notna() & x.notna()
        y_valid = y[valid_idx]
        x_valid = x[valid_idx]
        
        if len(y_valid) < self.min_est_days:
            logger.warning(f"Event {event_id} has insufficient estimation data ({len(y_valid)} days)")
            return {}
            
        # OLS regression
        beta, alpha, r_value, p_value, std_err = stats.linregress(x_valid, y_valid)
        
        # Calculate residuals and estimation window variance
        predictions = alpha + beta * x_valid
        residuals = y_valid - predictions
        dof = len(y_valid) - 2
        sigma_sq = np.sum(residuals**2) / dof
        
        return {
            'alpha': alpha,
            'beta': beta,
            'r_squared': r_value**2,
            'sigma_sq': sigma_sq,
            'est_days': len(y_valid),
            'mean_market_est': x_valid.mean(),
            'sum_sq_market_est': np.sum((x_valid - x_valid.mean())**2)
        }

    def calculate_ar_car(self, event_id: str, event_window: Tuple[int, int], model_params: Dict[str, float], shift: int = 0) -> Tuple[pd.Series, float, pd.Series]:
        """
        Calculates daily Abnormal Returns (AR) and Cumulative Abnormal Return (CAR) 
        for a given event and event window [t1, t2], with an optional shift.
        Returns:
            ar_series: Daily abnormal returns.
            car: Cumulative abnormal return.
            standardized_ar: Daily standardized abnormal returns (used in Patell/BMP tests).
        """
        t1, t2 = event_window
        alpha = model_params['alpha']
        beta = model_params['beta']
        sigma_sq = model_params['sigma_sq']
        T_i = model_params['est_days']
        x_bar = model_params['mean_market_est']
        SS_m = model_params['sum_sq_market_est']
        
        # Slice event window returns with shift
        y_ev = self.stock_returns.loc[t1 + shift:t2 + shift, event_id].copy()
        x_ev = self.market_returns.loc[t1 + shift:t2 + shift, event_id].copy()
        
        # Re-index to non-shifted event days [t1, t2] for alignment
        y_ev.index = list(range(t1, t2 + 1))
        x_ev.index = list(range(t1, t2 + 1))
        
        # Calculate AR
        ar = y_ev - (alpha + beta * x_ev)
        car = ar.sum()
        
        # Calculate daily standardized abnormal returns (Patell's adjustment for forecast error)
        standardized_ar = pd.Series(index=ar.index, dtype='float64')
        for t in ar.index:
            x_t = x_ev[t]
            forecast_factor = 1.0 + (1.0 / T_i) + ((x_t - x_bar) ** 2) / SS_m
            s_t = np.sqrt(sigma_sq * forecast_factor)
            standardized_ar[t] = ar[t] / s_t
            
        return ar, car, standardized_ar

    def analyze_sample(self, event_ids: List[str], event_window: Tuple[int, int], shift_dict: Dict[str, int] = None) -> Dict[str, Any]:
        """
        Aggregates event study results across a sample of events.
        Computes mean CAR, and performs Patell's Z, BMP, and Wilcoxon tests.
        """
        t1, t2 = event_window
        L = t2 - t1 + 1 # Window length
        
        cars = []
        ar_matrix = []
        standardized_cars = []
        
        for ev_id in event_ids:
            ev_shift = shift_dict.get(ev_id, 0) if shift_dict else 0
            params = self.run_market_model(ev_id, shift=ev_shift)
            if not params:
                continue
                
            ar, car, sar = self.calculate_ar_car(ev_id, event_window, params, shift=ev_shift)
            cars.append(car)
            ar_matrix.append(ar.values)
            
            # Standardized CAR for Patell's test
            T_i = params['est_days']
            df_factor = (T_i - 2) / (T_i - 4)
            standardized_car = sar.sum() / np.sqrt(L * df_factor)
            standardized_cars.append(standardized_car)
            
        N = len(cars)
        if N == 0:
            return {"status": "No valid events processed"}
            
        cars = np.array(cars)
        standardized_cars = np.array(standardized_cars)
        ar_matrix = np.array(ar_matrix) # Shape (N, L)
        
        mean_car = np.mean(cars)
        median_car = np.median(cars)
        pct_positive = np.sum(cars > 0) / N
        
        # 1. Patell's Z-test (Parametric)
        # Z_Patell = sum(S_i) / sqrt(N)
        patell_z = np.sum(standardized_cars) / np.sqrt(N)
        patell_p = 2 * (1 - stats.norm.cdf(abs(patell_z)))
        
        # 2. Boehmer, Musumeci, and Poulsen (BMP) Z-test (Parametric - controls for event-induced variance)
        # Z_BMP = mean(S_i) / (sd(S_i) / sqrt(N))
        mean_sar = np.mean(standardized_cars)
        sd_sar = np.std(standardized_cars, ddof=1) if N > 1 else 1.0
        if sd_sar > 0:
            bmp_z = (mean_sar * np.sqrt(N)) / sd_sar
            bmp_p = 2 * (1 - stats.norm.cdf(abs(bmp_z)))
        else:
            bmp_z, bmp_p = np.nan, np.nan
            
        # 3. Wilcoxon Signed-Rank Test (Non-parametric)
        if N >= 5:
            wilcoxon_stat, wilcoxon_p = stats.wilcoxon(cars)
        else:
            wilcoxon_stat, wilcoxon_p = np.nan, np.nan
            
        # 4. Standard cross-sectional t-test (t = mean_car / (sd_car / sqrt(N)))
        sd_car = np.std(cars, ddof=1) if N > 1 else 1.0
        if sd_car > 0:
            t_stat = (mean_car * np.sqrt(N)) / sd_car
            t_p = 2 * (1 - stats.t.cdf(abs(t_stat), df=N-1))
        else:
            t_stat, t_p = np.nan, np.nan
            
        return {
            "sample_size": N,
            "mean_car": float(mean_car),
            "median_car": float(median_car),
            "pct_positive": float(pct_positive),
            "patell_z": float(patell_z),
            "patell_p": float(patell_p),
            "bmp_z": float(bmp_z),
            "bmp_p": float(bmp_p),
            "wilcoxon_p": float(wilcoxon_p),
            "t_stat": float(t_stat),
            "t_p": float(t_p),
            "cars": cars.tolist()
        }

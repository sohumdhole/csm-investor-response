import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Tuple, Any
import os

def set_style():
    """Applies modern academic design styles to matplotlib charts."""
    plt.rcParams['figure.figsize'] = (10, 6)
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Liberation Sans']
    plt.rcParams['axes.edgecolor'] = '#cccccc'
    plt.rcParams['axes.linewidth'] = 0.8
    plt.rcParams['grid.color'] = '#eeeeee'
    plt.rcParams['grid.linewidth'] = 0.5
    plt.rcParams['xtick.color'] = '#555555'
    plt.rcParams['ytick.color'] = '#555555'
    plt.rcParams['xtick.labelsize'] = 10
    plt.rcParams['ytick.labelsize'] = 10
    sns.set_theme(style="whitegrid", palette="muted")

def plot_car_event_study(mean_car_series: pd.Series, std_err_series: pd.Series, 
                         window_title: str, output_path: str = None):
    """
    Plots mean CAR over relative trading days with 95% confidence intervals.
    """
    set_style()
    fig, ax = plt.subplots()
    
    t_days = mean_car_series.index
    mean_car = mean_car_series.values
    std_err = std_err_series.values
    
    # 95% CI
    ci_lower = mean_car - 1.96 * std_err
    ci_upper = mean_car + 1.96 * std_err
    
    # Plot line and fill CI
    ax.plot(t_days, mean_car, color='#1f77b4', linewidth=2.0, label='Mean CAR')
    ax.fill_between(t_days, ci_lower, ci_upper, color='#1f77b4', alpha=0.15, label='95% Confidence Interval')
    
    # Customize axes
    ax.axhline(0, color='black', linestyle='--', linewidth=0.8)
    ax.axvline(0, color='red', linestyle=':', linewidth=1.2, label='CSM Announcement (t=0)')
    
    ax.set_title(f"Investor Response: Cumulative Abnormal Returns ({window_title})", fontsize=12, fontweight='bold', pad=15)
    ax.set_xlabel("Relative Trading Days", fontsize=10, labelpad=10)
    ax.set_ylabel("Cumulative Abnormal Return (CAR)", fontsize=10, labelpad=10)
    
    ax.set_xticks(t_days)
    ax.legend(loc='upper left', frameon=True, facecolor='white', edgecolor='#e2e2e2')
    
    plt.tight_layout()
    
    if output_path:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        plt.savefig(output_path, dpi=300)
        plt.close()
        print(f"Saved CAR plot to {output_path}")
    else:
        plt.show()

def plot_parallel_trends(estimates: List[Dict[str, Any]], outcome_name: str, 
                         output_path: str = None):
    """
    Plots event-time Difference-in-Differences coefficients against relative quarters,
    including 95% confidence interval bars.
    """
    set_style()
    fig, ax = plt.subplots()
    
    df_est = pd.DataFrame(estimates)
    
    rel_q = df_est['relative_quarter'].values
    coefs = df_est['coef'].values
    ci_low = df_est['ci_lower'].values
    ci_high = df_est['ci_upper'].values
    
    # Plot coefficient points and error bars
    errors = [coefs - ci_low, ci_high - coefs]
    ax.errorbar(rel_q, coefs, yerr=errors, fmt='o', color='#2ca02c', 
                ecolor='#2ca02c', elinewidth=1.5, capsize=4, markersize=6, 
                label='Treatment Effect (Beta_tau)')
    
    # Custom design lines
    ax.axhline(0, color='black', linestyle='--', linewidth=0.8)
    ax.axvline(-1, color='gray', linestyle=':', linewidth=1.0, label='Pre-Adoption Reference Period (t=-1)')
    ax.axvline(0, color='red', linestyle='-.', linewidth=1.0, label='CSM Adoption Quarter (t=0)')
    
    # Text labels
    ax.set_title(f"Parallel Trends Check: Event-Time DiD Coefficients for {outcome_name}", 
                 fontsize=12, fontweight='bold', pad=15)
    ax.set_xlabel("Quarters Relative to CSM Adoption Date (t=0)", fontsize=10, labelpad=10)
    ax.set_ylabel(f"Causal Effect on {outcome_name}", fontsize=10, labelpad=10)
    
    # Force integer ticks on x axis
    ax.set_xticks(rel_q)
    ax.legend(loc='lower left', frameon=True, facecolor='white', edgecolor='#e2e2e2')
    
    plt.tight_layout()
    
    if output_path:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        plt.savefig(output_path, dpi=300)
        plt.close()
        print(f"Saved parallel trends plot to {output_path}")
    else:
        plt.show()

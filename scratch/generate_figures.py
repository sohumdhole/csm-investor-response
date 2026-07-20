import os
import shutil
import matplotlib.pyplot as plt

def generate_conceptual_framework(output_path):
    """Draws Figure 1: Conceptual Research Framework."""
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.axis('off')
    
    # Define styles for boxes
    bbox_short = dict(boxstyle="round,pad=0.5", facecolor="#EBF3F9", edgecolor="#1F77B4", lw=1.5)
    bbox_long = dict(boxstyle="round,pad=0.5", facecolor="#F0F8EC", edgecolor="#2CA02C", lw=1.5)
    bbox_theory = dict(boxstyle="round,pad=0.4", facecolor="#FFF2CC", edgecolor="#D6B656", lw=1)
    
    # 1. Short-term (Pilot) path
    ax.text(0.1, 0.75, "CSM Strategic Leadership\nAnnouncements\n(CCO / VP Appointments)", 
            ha='center', va='center', bbox=bbox_short, fontsize=10, fontweight='bold', color="#1F77B4")
    
    ax.text(0.5, 0.75, "Market Signal\n(Information Asymmetry\nReduction)", 
            ha='center', va='center', bbox=bbox_theory, fontsize=9, style='italic')
    
    ax.text(0.9, 0.75, "Short-Term Investor\nResponse\n(Abnormal Stock Returns)", 
            ha='center', va='center', bbox=bbox_short, fontsize=10, fontweight='bold', color="#1F77B4")
    
    # 2. Long-term (Proposed PhD) path
    ax.text(0.1, 0.25, "CSM Organizational Adoption\n& Capability Development", 
            ha='center', va='center', bbox=bbox_long, fontsize=10, fontweight='bold', color="#2CA02C")
    
    ax.text(0.5, 0.25, "Dynamic Capability\n(Resource-Based View / Dynamic\nCapabilities Framework)", 
            ha='center', va='center', bbox=bbox_theory, fontsize=9, style='italic')
    
    ax.text(0.9, 0.25, "Long-Term Operational\n& Financial Performance\n(Growth, Margin, S&M Efficiency)", 
            ha='center', va='center', bbox=bbox_long, fontsize=10, fontweight='bold', color="#2CA02C")
    
    # Draw arrows
    # Short-term arrows
    ax.annotate("", xy=(0.32, 0.75), xytext=(0.28, 0.75), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1F77B4"))
    ax.annotate("", xy=(0.72, 0.75), xytext=(0.68, 0.75), arrowprops=dict(arrowstyle="->", lw=1.5, color="#1F77B4"))
    
    # Long-term arrows
    ax.annotate("", xy=(0.32, 0.25), xytext=(0.28, 0.25), arrowprops=dict(arrowstyle="->", lw=1.5, color="#2CA02C"))
    ax.annotate("", xy=(0.72, 0.25), xytext=(0.68, 0.25), arrowprops=dict(arrowstyle="->", lw=1.5, color="#2CA02C"))
    
    # Add vertical divider and labels
    ax.axhline(0.5, color="#cccccc", linestyle="--", lw=1)
    ax.text(0.5, 0.95, "Short-Term Market Signaling (Completed Event Study Pilot)", 
            ha='center', va='center', fontsize=10, fontweight='bold', color="#1F77B4")
    ax.text(0.5, 0.05, "Long-Term Operational Consequences (Proposed PhD Research Programme)", 
            ha='center', va='center', fontsize=10, fontweight='bold', color="#2CA02C")
    
    plt.tight_layout()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300)
    plt.close()
    print(f"Generated Figure 1: {output_path}")

def generate_causal_identification(output_path):
    """Draws Figure 3: Proposed Staggered DiD Causal Identification Design."""
    fig, ax = plt.subplots(figsize=(10.5, 5.5))
    
    # 1. Representative trajectories
    t_pre = [-8, -6, -4, -2, 0]
    t_post = [0, 2, 4, 6, 8]
    
    # Cohort A (Treated at t=0)
    y_treat_a_pre = [12, 12.5, 13, 13.5, 14]
    y_treat_a_post = [14, 15.5, 17, 18.5, 20]
    
    # Control for Cohort A
    y_control_a_pre = [11, 11.5, 12, 12.5, 13]
    y_control_a_post = [13, 13.5, 14, 14.5, 15]
    
    # Cohort B (Treated at t=4 - Staggered Timing)
    t_pre_b = [-8, -6, -4, -2, 0, 2, 4]
    t_post_b = [4, 6, 8]
    y_treat_b_pre = [8.5, 9, 9.5, 10, 10.5, 11, 11.5]
    y_treat_b_post = [11.5, 13, 14.5]
    
    # Plot trajectories
    ax.plot(t_pre + t_post[1:], y_treat_a_pre + y_treat_a_post[1:], 
            color='#1F77B4', linestyle='-', marker='o', lw=2, label='Treated Cohort A (CSM Announcement at t=0)')
    ax.plot(t_pre + t_post[1:], y_control_a_pre + y_control_a_post[1:], 
            color='#7F7F7F', linestyle='--', marker='s', lw=1.5, label='Matched Control Pool (Cohort A)')
    ax.plot(t_pre_b + t_post_b[1:], y_treat_b_pre + y_treat_b_post[1:], 
            color='#2CA02C', linestyle='-', marker='^', lw=1.8, label='Treated Cohort B (Staggered Announcement at t=4)')
    
    # Pre-treatment Matching Period (t in [-8, -5])
    ax.axvspan(-8, -5, color='#EBF3F9', alpha=0.3)
    ax.text(-6.5, 23.5, "Matching Window\n[t = -8 to -5]", ha='center', va='center', fontsize=8, color="#1F77B4", fontweight='bold')
    
    # Pre-Trend Diagnostic Period (t in [-4, -1])
    ax.axvspan(-4, -1, color='#FFF2CC', alpha=0.3)
    ax.text(-2.5, 21.8, "Pre-Trend Diagnostics\n[t = -4 to -1]\n(Limited Evidence)", ha='center', va='center', fontsize=8, color="#B27A00", fontweight='bold')
    
    # Post-Treatment ATT Estimation Period (t in [0, 8])
    ax.axvspan(0, 8, color='#F0F8EC', alpha=0.25)
    ax.text(4, 23.5, "Post-Treatment Window\n[t = 0 to +8]", ha='center', va='center', fontsize=8, color="#2CA02C", fontweight='bold')
    
    # Vertical line for Event Time 0 (Cohort A treatment)
    ax.axvline(0, color='red', linestyle=':', lw=2)
    
    # Vertical line for Cohort B treatment (t=4)
    ax.axvline(4, color='#2CA02C', linestyle=':', lw=1.5)
    
    # Set labels, ticks and styling
    ax.set_xlabel("Event Time (Quarters relative to Cohort A announcement)", fontsize=10)
    ax.set_ylabel("Firm Performance Outcome (Y_it)", fontsize=10)
    ax.set_title("Proposed Staggered DiD Causal Identification Design", fontsize=12, fontweight='bold', pad=30)
    
    ax.set_xticks([-8, -6, -4, -2, 0, 2, 4, 6, 8])
    ax.set_xticklabels(['t = -8', 't = -6', 't = -4', 't = -2', 't = 0', 't = +2', 't = +4', 't = +6', 't = +8'])
    ax.set_ylim(6, 25)
    ax.grid(True, linestyle=':', alpha=0.5)
    
    # Add a legend outside the plotting area on the right
    ax.legend(bbox_to_anchor=(1.02, 0.5), loc='center left', fontsize=8, framealpha=0.9)
    
    plt.tight_layout()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Generated Figure 3: {output_path}")

def main():
    fig_dir = "paper/figures"
    os.makedirs(fig_dir, exist_ok=True)
    
    # 1. Generate Figures
    generate_conceptual_framework(os.path.join(fig_dir, "conceptual_framework.png"))
    generate_causal_identification(os.path.join(fig_dir, "causal_identification.png"))
    
    # 2. Copy the existing clean CAR plot
    src_car = "results/figures/car_plot_[-1,1].png"
    dest_car = os.path.join(fig_dir, "car_plot_clean_[-1,1].png")
    if os.path.exists(src_car):
        shutil.copy(src_car, dest_car)
        print(f"Copied {src_car} to {dest_car}")
    else:
        print(f"Warning: {src_car} not found!")

if __name__ == "__main__":
    main()

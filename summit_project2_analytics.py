"""
summit_project2_analytics.py
Cargo Insurance & Claims Analysis
Employer: Summit Logistics Canada
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"


def main():
    rng = np.random.default_rng(1303)
    months = np.arange(1, 25); xlabels = [f"M{i}" for i in range(1, 25)]
    base_cr = 2.4
    claim_rate = base_cr + rng.normal(0, 0.22, 24) + np.sin(np.linspace(0, 2*np.pi, 24)) * 0.28
    claim_rate = np.clip(claim_rate, 1.5, 4.5)
    quarters_y1 = [0.58, 0.52, 0.39, 0.47]; quarters_y2 = [0.55, 0.5, 0.44, 0.51]
    all_q = quarters_y1 + quarters_y2
    qtr_labels = [f"Q{i}" for i in range(1, 9)]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor(LGREY); ax1.set_facecolor("white"); ax2.set_facecolor("white")
    ax1.plot(months, claim_rate, color=RED, linewidth=2, marker="o", markersize=3)
    ax1.axhline(base_cr, color=SLATE, linestyle="--", linewidth=1, label=f"Base {base_cr}%")
    ax1.set_title("Cargo Claim Rate -- Summit Logistics Canada", fontsize=10, color=NAVY, fontweight="bold")
    ax1.set_xlabel("Month", fontsize=8); ax1.set_ylabel("Claim Rate (%)", fontsize=8)
    ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7); ax1.legend(fontsize=7)
    pcr = np.argmax(claim_rate); tcr = np.argmin(claim_rate)
    ax1.annotate(f"Peak M{pcr+1}: {claim_rate[pcr]:.2f}%", xy=(months[pcr], claim_rate[pcr]),
        xytext=(months[pcr]-5, claim_rate[pcr]+0.18), fontsize=7, color=RED, arrowprops=dict(arrowstyle="-", color=RED))
    ax1.annotate(f"Low M{tcr+1}: {claim_rate[tcr]:.2f}%", xy=(months[tcr], claim_rate[tcr]),
        xytext=(months[tcr]+1, claim_rate[tcr]-0.22), fontsize=7, color=TEAL, arrowprops=dict(arrowstyle="-", color=TEAL))
    x = np.arange(len(qtr_labels))
    ax2.bar(x, all_q, color=[NAVY, TEAL, AMBER, SLATE]*2, alpha=0.82)
    ax2.set_xticks(x); ax2.set_xticklabels(qtr_labels, fontsize=7)
    ax2.set_title("Insurance Premium Ratio -- Quarterly", fontsize=10, color=NAVY, fontweight="bold")
    ax2.set_xlabel("Quarter", fontsize=8); ax2.set_ylabel("Premium/Value Ratio (%)", fontsize=8)
    fig.tight_layout(pad=1.5)
    fig.savefig("summit_project2_chart.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("Saved: summit_project2_chart.png")

if __name__ == "__main__":
    main()

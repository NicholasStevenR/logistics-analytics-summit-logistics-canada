"""
summit_project1_analytics.py
Freight Cost & Transit Time Analysis
Employer: Summit Logistics Canada
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"


def main():
    rng = np.random.default_rng(1302)
    months = np.arange(1, 25); xlabels = [f"M{i}" for i in range(1, 25)]
    contract_rate = 2100
    freight_cost = contract_rate + rng.normal(0, 158, 24) + np.sin(np.linspace(0, 2*np.pi, 24)) * 105
    freight_cost = np.clip(freight_cost, 1300, 2950).astype(int)
    base_tt = 21.2
    transit_time = base_tt + rng.normal(0, 1.12, 24)
    transit_time = np.clip(transit_time, 17.2, 28.0)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor(LGREY); ax1.set_facecolor("white"); ax2.set_facecolor("white")
    ax1.plot(months, freight_cost, color=TEAL, linewidth=2, marker="o", markersize=3, label="Freight Cost (CAD)")
    ax1.axhline(contract_rate, color=SLATE, linestyle="--", linewidth=1, label=f"Contract ${contract_rate:,}")
    ax1.set_title("Freight Cost Variance -- Summit Logistics Canada", fontsize=10, color=NAVY, fontweight="bold")
    ax1.set_xlabel("Month", fontsize=8); ax1.set_ylabel("Cost (CAD)", fontsize=8)
    ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7); ax1.legend(fontsize=7)
    pfc = np.argmax(freight_cost); tfc = np.argmin(freight_cost)
    ax1.annotate(f"Peak M{pfc+1}: ${freight_cost[pfc]:,}", xy=(months[pfc], freight_cost[pfc]),
        xytext=(months[pfc]-5, freight_cost[pfc]+80), fontsize=7, color=RED, arrowprops=dict(arrowstyle="-", color=RED))
    ax1.annotate(f"Trough M{tfc+1}: ${freight_cost[tfc]:,}", xy=(months[tfc], freight_cost[tfc]),
        xytext=(months[tfc]+1, freight_cost[tfc]-145), fontsize=7, color=TEAL, arrowprops=dict(arrowstyle="-", color=TEAL))
    ax2.bar(months, transit_time, color=AMBER, alpha=0.75, label="Transit Time (days)")
    ax2.axhline(base_tt, color=SLATE, linestyle="--", linewidth=1, label=f"Base {base_tt}d")
    ax2.set_title("Transit Time -- 24 Months", fontsize=10, color=NAVY, fontweight="bold")
    ax2.set_xlabel("Month", fontsize=8); ax2.set_ylabel("Transit Time (days)", fontsize=8)
    ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7); ax2.legend(fontsize=7)
    ptt = np.argmax(transit_time)
    ax2.annotate(f"Peak M{ptt+1}: {transit_time[ptt]:.1f}d", xy=(months[ptt], transit_time[ptt]),
        xytext=(months[ptt]-4, transit_time[ptt]+0.8), fontsize=7, color=RED, arrowprops=dict(arrowstyle="-", color=RED))
    fig.tight_layout(pad=1.5)
    fig.savefig("summit_project1_chart.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print("Saved: summit_project1_chart.png")

if __name__ == "__main__":
    main()

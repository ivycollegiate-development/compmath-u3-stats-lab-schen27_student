from stats_engine import load, summarise, group_summary, numeric
from privacy_filter import privacy_gate, describe_result, anonymize, k_value
import matplotlib.pyplot as plt
import statistics as st

DATA = "data/u3_project_dataset.csv"
PUBLISHED_FIELDS = ["Age"]          # the lesson from L15: NOT Age + City
GROUP_COLS = ["City", "Membership_Tier"]
MIN_K = 5

def load_publishable(path):
    """Load, anonymize, gate. Returns rows only if the gate passed."""
    rows = anonymize(load(path))
    ok, problems, warnings = privacy_gate(rows, PUBLISHED_FIELDS, GROUP_COLS, MIN_K)
    print(describe_result(ok, problems, warnings))
    if not ok:
        raise SystemExit("refusing to draw: privacy gate failed")
    return rows

def chart_spend_distribution(rows, ax):
    """Histogram of Spend_USD -- shows the skew the mean hides."""
    values = numeric(rows, "Spend_USD")
    ax.hist(values, bins=20, color="#3b5b8c", edgecolor="white")
    ax.set_xlabel("Spend (USD)")
    ax.set_ylabel("Number of members")
    ax.set_title("Spend per member is right-skewed")
    ax.text(0.98, 0.95,
            f"median ${st.median(values):,.2f}\n"
            f"mean   ${st.mean(values):,.2f}\n"
            "the mean is pulled by a few very large values",
            transform=ax.transAxes, ha="right", va="top", fontsize=8,
            bbox=dict(boxstyle="round", facecolor="#fff8e1", edgecolor="#d0a000"))

def chart_spend_by_city(rows, ax):
    """Median spend by city -- NOT the mean, and the title says so."""
    groups = group_summary(rows, "Spend_USD", "City")
    cities = list(groups.keys())
    medians = [groups[c]["median"] for c in cities]
    ax.bar(cities, medians, width=0.6, color="#00695c")
    ax.set_ylim(0, max(medians) * 1.3)
    ax.set_ylabel("Median spend (USD)")
    ax.set_title("Median spend by city")
    for i, c in enumerate(cities):
        s = groups[c]
        ax.text(i, s["median"], f"n={s['n']}", ha="center", va="bottom", fontsize=7)

def draw_all_charts(rows):
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.5))
    chart_spend_distribution(rows, axes[0])
    chart_spend_by_city(rows, axes[1])
    fig.suptitle("Member statistics — anonymized, k>=5, no direct identifiers", fontsize=13)
    fig.tight_layout()
    fig.savefig("dashboard.png", dpi=110)
    print("wrote dashboard.png")

if __name__ == "__main__":
    publishable = load_publishable(DATA)
    draw_all_charts(publishable)

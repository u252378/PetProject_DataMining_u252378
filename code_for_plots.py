from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd
import seaborn as sns


# PS02, Setup: load the cleaned dataset with pandas.
folder = Path(__file__).resolve().parent
walks = pd.read_csv(folder / "walks_clean.csv")

# PS02, group summaries: count observations and compare means and medians.
summary = walks.groupby("shoe_type")["duration_seconds"].agg(["count", "mean", "median"])
print(summary.round(2).to_string())

# Project-specific: display seconds in the same minutes:seconds format as the report.
def format_time(seconds, position):
    minutes, seconds = divmod(int(seconds), 60)
    return f"{minutes}:{seconds:02d}"


sns.set_theme(style="whitegrid")

# PS02, price by neighbourhood: box plots compare distributions by category.
shoe_order = ["sneakers", "black cowboy boots", "brown boots", "grey boots"]
shoe_colors = dict(zip(shoe_order, ["#87b8c5", "#bc8c75", "#ba9880", "#a3a9b0"]))
counts = walks["shoe_type"].value_counts()

fig, ax = plt.subplots(figsize=(7, 4))
sns.boxplot(data=walks, x="shoe_type", y="duration_seconds", hue="shoe_type",
            order=shoe_order, palette=shoe_colors, legend=False, width=.52, ax=ax)
shoe_labels = ["Sneakers", "Black cowboy\nboots", "Brown boots", "Grey boots"]
ax.set_xticks(range(len(shoe_order)))
ax.set_xticklabels([f"{label}\n(n={counts[shoe]})"
                    for label, shoe in zip(shoe_labels, shoe_order)], fontsize=9)
ax.set(xlabel="", ylabel="Walk duration (min:sec)", ylim=(385, 485))
ax.set_yticks(range(390, 481, 15))
ax.yaxis.set_major_formatter(FuncFormatter(format_time))
sns.despine()
fig.tight_layout()
fig.savefig(folder / "footwear_boxplot.png", dpi=300)
plt.close(fig)

# PS07, scatter plot of projected points: colour individual observations by group.
group_colors = {"sneakers": "#07586c", "boots": "#8d402c"}
fig, ax = plt.subplots(figsize=(6, 4))
sns.scatterplot(data=walks, x="temperature_c", y="duration_seconds", hue="footwear_group",
                style="footwear_group", hue_order=["sneakers", "boots"],
                markers={"sneakers": "o", "boots": "^"}, palette=group_colors, s=60, ax=ax)
ax.set(xlabel="Temperature (°C)", ylabel="Walk duration (min:sec)", ylim=(385, 485))
ax.set_xticks(range(8, 21, 2))
ax.set_yticks(range(390, 481, 15))
ax.yaxis.set_major_formatter(FuncFormatter(format_time))
ax.legend(loc="upper center", bbox_to_anchor=(.5, 1.14), ncol=2, fontsize=9, frameon=False)
sns.despine()
fig.tight_layout()
fig.savefig(folder / "temperature_scatter.png", dpi=300)
plt.close(fig)

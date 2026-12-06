from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd
import seaborn as sns


# PS02, Setup: load a CSV with pandas and prepare the columns for analysis.
folder = Path(__file__).resolve().parent
walks = pd.read_csv(folder / "data" / "walks_raw.csv")
walks["departure_time"] = walks["departure"].str.strip()
walks["temperature_c"] = pd.to_numeric(walks["temperature_c"])
shoe_names = {
    "sneakers": "sneakers",
    "white sneakers": "sneakers",
    "brown boots": "brown boots",
    "black cowboy boots": "black cowboy boots",
    "gray heeled boots": "grey boots",
    "gray boots": "grey boots",
}
walks["shoe_type"] = walks["shoe_label"].str.strip().str.lower().map(shoe_names)
if walks["shoe_type"].isna().any():
    raise ValueError("A shoe label is missing from shoe_names.")
walks["footwear_group"] = walks["shoe_type"].where(walks["shoe_type"] == "sneakers", "boots")

# Project-specific: convert the phone stopwatch format to seconds.
stopwatch = walks["stopwatch"].str.split(":", expand=True)
walks["duration_seconds"] = 60 * stopwatch[0].astype(int) + stopwatch[1].astype(float)

# PS01, missing values: mark the missing readings and fill them explicitly.
# PS02, groupby/transform: calculate one value per departure slot.
# PS07, median split: use median as the summary, here for numeric imputation.
estimated_temperature = walks["temperature_c"].isna()
slot_median = walks.groupby("departure_time")["temperature_c"].transform("median")
walks["temperature_c"] = walks["temperature_c"].fillna(slot_median)
if walks["temperature_c"].isna().any():
    raise ValueError("A departure time has no observed temperatures to use for imputation.")

columns = ["walk_id", "departure_time", "shoe_type", "footwear_group",
           "duration_seconds", "temperature_c", "notes"]
walks[columns].to_csv(folder / "data" / "walks_clean.csv", index=False, float_format="%.2f")

# PS02, group summaries: count observations and compare means and medians.
summary = walks.groupby("shoe_type")["duration_seconds"].agg(["count", "mean", "median"])
print(summary.round(2).to_string())
print("\nEstimated temperatures:")
print(walks.loc[estimated_temperature,
                ["walk_id", "departure_time", "temperature_c"]].to_string(index=False))

# Project-specific: display seconds in the same minutes:seconds format as the report.
def format_time(seconds, position):
    minutes, seconds = divmod(int(seconds), 60)
    return f"{minutes}:{seconds:02d}"


sns.set_theme(style="whitegrid")
figures = folder / "figures"
figures.mkdir(exist_ok=True)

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
fig.savefig(figures / "footwear_boxplot.png", dpi=300)
plt.close(fig)

# PS07, scatter plot of projected points: colour individual observations by group.
group_colors = {"sneakers": "#07586c", "boots": "#8d402c"}
observed = walks[~estimated_temperature]
estimated = walks[estimated_temperature]

fig, ax = plt.subplots(figsize=(6, 4))
sns.scatterplot(data=observed, x="temperature_c", y="duration_seconds", hue="footwear_group",
                style="footwear_group", hue_order=["sneakers", "boots"],
                markers={"sneakers": "o", "boots": "^"}, palette=group_colors, s=60, ax=ax)
# Project-specific: the imputed temperature has its own marker and legend entry.
ax.scatter(estimated["temperature_c"], estimated["duration_seconds"], marker="D", s=68,
           facecolors="none", edgecolors="#8d402c", linewidths=1.5,
           label="Boots (estimated temperature)")
ax.set(xlabel="Temperature (°C)", ylabel="Walk duration (min:sec)", ylim=(385, 485))
ax.set_xticks(range(8, 21, 2))
ax.set_yticks(range(390, 481, 15))
ax.yaxis.set_major_formatter(FuncFormatter(format_time))
ax.legend(loc="upper center", bbox_to_anchor=(.5, 1.14), ncol=3, fontsize=9, frameon=False)
sns.despine()
fig.tight_layout()
fig.savefig(figures / "temperature_scatter.png", dpi=300)
plt.close(fig)

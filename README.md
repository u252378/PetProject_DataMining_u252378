# My Morning Walk to the Metro

Data Mining personal project by Anna Vargas Castillo. I timed 25 walks from my flat to the same metro entrance to see how long I took in different shoes and whether the times varied with temperature.

## Run the analysis

From the repository folder, use Python 3.10 or later:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python code_for_plots.py
```

The script recreates the cleaned CSV and both figures. It also prints the count, mean and median walking times for each shoe type.

| File | Contents |
| --- | --- |
| `data/walks_raw.csv` | Transcribed stopwatch log. The first walk has a blank temperature. |
| `data/walks_clean.csv` | Standardized shoe names, durations in seconds and the filled temperature. |
| `code_for_plots.py` | Data cleaning and figure generation, with practice references beside the relevant code. |
| `figures/footwear_boxplot.png` | Walking times for sneakers, black cowboy boots, brown boots and grey boots. |
| `figures/temperature_scatter.png` | Temperature and walking time by broad shoe group. The open diamond marks the estimated reading. |

## Cleaning decisions

- White sneakers are grouped with sneakers. Grey boots and grey heeled boots are grouped as grey boots. Walk 4 was confirmed to be in black cowboy boots.
- The first walk, at 08:00, is missing its temperature. Its replacement of 14 °C is the median of the ten other observed 08:00 temperatures. The script identifies the estimate from the blank value in the raw CSV and marks it separately in the scatter plot.
- Walk IDs preserve recording order. The repository excludes exact calendar dates and route endpoints. Blank notes mean no note was recorded.

## Class practices used

| Practice | Pattern adapted for this project |
| --- | --- |
| PS01, missing values | Identify missing entries and replace them with a documented value. PS01 uses a mode for categorical data. Here the missing feature is numeric, so the script uses a same-slot median. |
| PS02, data preparation | Load data with pandas, summarize groups with `groupby`, compute group-specific values with `transform`, and compare distributions with a Seaborn box plot. |
| PS07, dimensionality reduction | Use a median as a numerical summary and plot individual observations with Seaborn, colouring them by group. The metro plot uses the original temperature and duration columns. |

## Generative AI

I recorded the walks. I used ChatGPT to help organize the repository, adapt the class plotting patterns, write the cleaning and plotting script, and document the missing temperature estimate.

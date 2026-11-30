# Diamonds Price Analysis

Exploratory data analysis of 53,940 diamonds with **pandas, NumPy and matplotlib**.
Question: **what drives a diamond's price, and why does the "Ideal" cut look cheap?**

## Dataset

`diamonds.csv`: 10 columns.

| Column | Meaning |
|---|---|
| carat | weight |
| cut | Fair < Good < Very Good < Premium < Ideal |
| color | D (best) to J (worst) |
| clarity | I1 (worst) to IF (best) |
| depth, table | proportions of the stone, in % |
| x, y, z | length, width, depth in mm |
| price | price in USD |

## Cleaning

| Problem | Action | Rows removed |
|---|---|---|
| Duplicate rows | `drop_duplicates()` | 146 |
| Impossible dimensions (x, y or z = 0) | removed | 19 |
| 2 extreme outliers in `y` (58.9 mm and 31.8 mm) | removed | 2 |

53,940 rows before, **53,773** after. No missing values.

## New columns

- `price_per_carat` = price / carat
- `volume` = x * y * z
- `size_group` = carat split with `pd.cut` into small (< 0.4), medium (0.4 to 0.7), large (0.7 to 1.04) and huge (1.04+)

## Key findings

### 1. Size drives price
Carat and volume both correlate **0.92** with price. They correlate 0.998 with each other, so they are one factor (size) measured two ways. `depth` (-0.01) and `table` (0.13) barely matter.

![Carat vs price](images/carat_vs_price.png)

### 2. Ideal looks cheap because it is small
Ideal has the lowest average price ($3,462) and the lowest average carat (0.70). Fair has an average of 1.04 carat and an average price of $4,341.

The size mix explains it: **33% of Ideal diamonds are small, versus 4% of Fair**. 45% of Fair diamonds are large.

![Size mix of each cut](images/size_mix_per_cut.png)

### 3. Compare at the same size and the paradox mostly disappears
Inside each size group, Ideal is about the same as Premium and Very Good. Fair is lower for large ($3,489 vs $4,197) and huge ($8,244 vs $9,320) diamonds.

In a narrow band of 0.9 to 1.1 carat, Ideal averages **$5,813** (2,653 diamonds) against **$3,856** for Fair (585 diamonds).

![Price per cut inside each size group](images/price_by_size_group.png)

**Limit:** color and clarity also differ between cuts, so cut alone is not proven to cause the gap. Cut is a secondary factor. Size is the main one.

## Other plots

- [Price histogram](images/price_histogram.png)
- [Average price per cut](images/avg_price_per_cut.png)
- [Price per carat by clarity](images/price_per_carat_by_clarity.png)
- [Correlation matrix](images/correlation_matrix.png)

## Run it

```bash
pip install pandas numpy matplotlib
python diamonds_project.py
```

Run it from the folder that contains `diamonds.csv`. Plots are saved to `images/`.

## What I practiced

`read_csv`, `drop_duplicates`, boolean filtering, `groupby`, `pivot` with `unstack`, `crosstab`, `pd.cut`, feature engineering, `corr`, and matplotlib (histogram, scatter, bar, stacked bar, heatmap, `savefig`).
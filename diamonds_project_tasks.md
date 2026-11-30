# Diamonds Mini Project: What drives diamond price?

Dataset: `diamonds.csv` (53,940 rows; columns: carat, cut, color, clarity, depth, table, price, x, y, z)
Tools: Python, pandas, NumPy, matplotlib. Script: `diamonds_project.py`

## Task 1: Load and inspect
- [x] Load the CSV
- [x] Head, shape, dtypes, describe, value_counts of `cut`
- [x] Check missing values and duplicate rows
- [x] Count zeros per column and find the bad rows (x, y or z = 0)

## Task 2: Clean
- [x] Remove duplicates
- [x] Remove rows where `x`, `y` or `z` equals 0
- [x] Find the 2 crazy outliers in `y` (sort + nlargest) and remove them
- [x] Check the result (zeros count, largest y after cleaning)

## Task 3: Answer these with pandas
- [x] 1. Average price per cut
- [x] 2. Median price per color
- [x] 3. Average price per clarity
- [x] 4. Average carat per cut
- [x] 5. The 10 most expensive diamonds
- [x] 6. How many diamonds are over 2 carats
- [x] 7. Which cut/color combination has the highest average price?

## Task 4: Create new columns
- [x] `price_per_carat`
- [x] `volume` (x * y * z)
- [x] `size_group` with `pd.cut`: small / medium / large / huge
- [x] Redo average price per cut, color, clarity using `price_per_carat`

## Task 5: Plots (matplotlib)
- [x] Histogram of price
- [x] Scatter: carat (x) vs price (y), with `alpha`
- [x] Bar chart: average price per cut
- [x] Bar chart: average price_per_carat per clarity
- [x] Correlation matrix: printed, plus heatmap (`imshow`, `vmin/vmax`, colorbar, ticks, title)
- [x] Every plot has a title and axis labels

## Task 6: Why does Ideal look cheap?
- [x] Average price per cut inside each size group (`groupby` + `unstack`, cuts ordered Fair -> Ideal)
- [x] Narrow band 0.9 to 1.1 carat: average price and row count per cut
- [x] Share of each size group inside each cut (`crosstab` with `normalize='index'`)
- [x] Plot: price per cut inside each size group
- [x] Plot: stacked bar of size mix per cut

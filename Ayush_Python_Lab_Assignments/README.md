# Ayush Keshri | Python Lab Assignments

B.Tech Computer Science and Engineering  
K.R. Mangalam University

This repository contains solutions for FPL19, FPL20, and FPL22.

## Requirements

Install the required Python libraries:

```bash
python -m pip install numpy pandas matplotlib seaborn
```

## FPL19: NumPy Array Analyzer

**File:** `FPL19.py`

- Creates a NumPy array from integer input.
- Displays maximum, minimum, and mean (two decimal places).
- Uses slicing `arr[1::2]` to display indices 1, 3, 5, ...
- Adds 5 to every element using a vectorized operation.

See `samples/FPL19_samples.txt` for three sample input/output pairs, including negative values and zero.

## FPL20: Pandas Filtering and Sorting

**File:** `FPL20.py`

- Stores student records in a Pandas DataFrame.
- Selects students with marks >= 60 and attendance >= 75.
- Sorts by marks descending, then name alphabetically.
- Displays the eligible count or `No Eligible Students`.

See `samples/FPL20_samples.txt` for three sample input/output pairs, including no eligible students and tied marks.

## FPL22: Sales Visualization

**File:** `FPL22.py`

- Stores labelled sales values in a Pandas DataFrame.
- Creates `sales_line.png` using Matplotlib.
- Creates `sales_bar.png` using Seaborn.
- Preserves input order in both charts.
- Displays total sales and the first label with the highest sales when values tie.

**The submitted charts in this repository were generated using Sample Input 1** from `samples/FPL22_samples.txt`.

See `samples/FPL22_samples.txt` for three sample input/output pairs.

## Files

- `FPL19.py` - NumPy array analysis
- `FPL20.py` - Pandas filtering and sorting
- `FPL22.py` - Sales charts and summary
- `sales_line.png` - Matplotlib line chart (Sample Input 1)
- `sales_bar.png` - Seaborn bar chart (Sample Input 1)
- `samples/` - Three sample input/output pairs for each program

## Run a program

```bash
python FPL19.py
python FPL20.py
python FPL22.py
```

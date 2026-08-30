# Matplotlib Subplots Demo

A small practice project demonstrating Matplotlib's `subplot()` function — arranging multiple charts within a single figure using a grid layout.

## About This Project

- Evenly-spaced values are generated using NumPy's `linspace()` function (`x`)
- A simple quadratic relationship is created using `y = x**2`
- `plt.subplot(rows, cols, index)` is used to place plots at different positions within a `2x2` grid
- Titles and axis labels (`X-axis`, `Y-axis`) are added to each subplot

## Concepts Covered

- `numpy.linspace()` — generating an evenly spaced numeric range
- `matplotlib.pyplot.subplot()` — dividing a figure into multiple grid cells
- Adding titles and axis labels
- Visualising multiple plots together

## Requirements

```
pandas
numpy
matplotlib
```

Install with:
```bash
pip install pandas numpy matplotlib
```

## How to Run

```bash
python subplot_demo.py
```

Or run the cells sequentially in a Jupyter Notebook / Google Colab.

## Output

Two figures are generated:
1. The first figure shows plots at different positions (1 and 4) within a `2x2` grid
2. The second figure shows subplot 2 and subplot 3, complete with titles and axis labels

## Author

Basharat

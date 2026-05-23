# CSE 218: Numerical Methods

This repository contains my CSE 218 numerical methods coursework. The code is primarily written in Python and focuses on implementing numerical algorithms, testing them on problem data, and visualizing results where useful.

## What This Repository Shows

- Implemented numerical methods directly instead of only calling library solvers.
- Used NumPy for array operations and Matplotlib for plotting computed results.
- Worked with root finding, systems of linear equations, interpolation, regression, and numerical integration.
- Translated mathematical procedures into executable code with iteration control, error checks, and result visualization.

## Contents

| Folder | Topic | Main Work |
| --- | --- | --- |
| `Homework1` | Root finding | Bisection and Newton-Raphson methods with iteration error reporting and function plotting |
| `Homework2` | Linear systems | Gaussian elimination with optional partial pivoting and back substitution |
| `Homework3` | Numerical integration | Trapezoidal and Simpson-style integration applied to a concentration/time problem |
| `Interpolation` | Interpolation | Newton divided-difference interpolation, Lagrange interpolation, nearest-point helper logic, and stock-index data |
| `Regression` | Regression models | Linear, polynomial, exponential, power, growth, and transformed regression examples with plots |

## Tech Stack

- Language: Python
- Libraries: NumPy, Matplotlib
- Additional file: one C++ scratch/problem file in `Regression`
- Concepts: approximation, iterative methods, error estimation, interpolation, curve fitting, numerical integration

## Running the Code

Install the Python dependencies if needed:

```bash
pip install numpy matplotlib
```

Then run a script from its folder:

```bash
cd Homework1
python 2005100.py
```

Some scripts use hard-coded sample data from the assignment. Others prompt for input or plot results using Matplotlib.

## Notes

This repository is organized around course assignments and experiments. The focus is on the numerical techniques themselves: how the formulas work, how errors change across iterations, and how different models fit data. The code demonstrates comfort with both mathematical implementation and practical plotting-based analysis.

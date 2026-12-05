# Iris Flower Analysis

## Problem / Research Question
This project investigates whether petal length and petal width differ across iris species. The goal is to compare the three species and identify which measurements separate them most clearly. This question is important because it shows how simple measurements can distinguish biological groups.

## Dataset Source and Usage Permissions
The dataset is the Iris dataset loaded from the public seaborn-data repository: https://github.com/mwaskom/seaborn-data. It is a public dataset used for teaching and demonstration. This repository does not include passwords, API keys, personal data, or restricted datasets.

## Methods and Tools
I used Python and Jupyter Notebook, with pandas for data cleaning and matplotlib/seaborn for visualization. The analysis steps are:
1. Load and inspect the data.
2. Check the summary statistics by species.
3. Create a box plot of petal length by species.
4. Create a scatter plot of petal length vs petal width.

## Key Findings
- Setosa has clearly shorter petals than the other two species.
- Petal length and petal width show a positive relationship within the dataset.
- The visualizations are saved as `fig1.png` and `fig2.png`.

## Limitation
One limitation is that the dataset is small and old, so the findings may not generalize to other iris populations.

## How to Run the Analysis
```bash
git clone https://github.com/zeyingchen60-maker/iris-portfolio-2026.git
cd iris-portfolio-2026
python -m pip install -r requirements.txt
python analysis.py

The script loads the example dataset through Seaborn, so the first download may require internet access. It produces two PNG files in the project directory.

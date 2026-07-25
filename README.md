# Titanic Survival Prediction – Data Cleaning Project

## Overview
This project focuses on data cleaning, exploratory analysis, handling missing values, and categorical encoding using the Kaggle Titanic dataset.

## Tasks Completed

### Assignment 1: Load Dataset & Summarize Statistics
- Loaded `titanic.csv` into a Pandas DataFrame.
- Used `.info()` to inspect columns and data types.
- Used `.describe()` to obtain summary statistics for numerical features.
- Identified missing values in `Age`, `Embarked`, and `Cabin`.

### Assignment 2: Handle Missing Data
- Imputed missing `Age` values using the median age.
- Imputed missing `Embarked` values using the mode (`'S'`).
- Handled `Cabin` column missing values by categorizing them as `'Unknown'`.

### Assignment 3: Categorical Variable Encoding
- Applied `LabelEncoder` to encode the `Sex` column (`male`/`female` -> `1`/`0`).
- Applied `OneHotEncoder` to encode the `Embarked` column into separate binary features (`Embarked_C`, `Embarked_Q`, `Embarked_S`).

### Mini Project 1: Visualization & Export
- Visualized the distribution of `Age` before and after median imputation using Matplotlib and Seaborn.
- Analyzed Age distribution with respect to survival status and passenger class.
- Exported the final cleaned dataset as `titanic_cleaned.csv`.

## Project Structure
- `titanic.csv`: Original dataset
- `titanic_cleaned.csv`: Cleaned output dataset
- `titanic_data_cleaning.py`: Python script for data cleaning and encoding
- `visualize_age.py`: Python script for visualization plots
- `titanic_data_cleaning.ipynb`: Jupyter notebook containing step-by-step code and analysis
- `images/`: Generated plots (`age_distribution.png`, `titanic_data_cleaning_visualizations.png`)

## How to Run

1. Run the data cleaning script:
   ```bash
   python titanic_data_cleaning.py
   ```

2. Run the visualization script:
   ```bash
   python visualize_age.py
   ```

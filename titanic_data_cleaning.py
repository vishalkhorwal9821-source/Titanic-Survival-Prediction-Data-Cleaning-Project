# Titanic Survival Prediction – Data Cleaning Project
# Name: Data Cleaning Assignment / Mini Project 1

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, OneHotEncoder

# -------------------------------------------------------------
# Assignment 1: Load Dataset & Summarize Stats
# -------------------------------------------------------------
print("--- Loading Dataset ---")
df = pd.read_csv('titanic.csv')

print("\nDataset Shape:", df.shape)
print("\n--- DataFrame Info (.info()) ---")
df.info()

print("\n--- Summary Statistics (.describe()) ---")
print(df.describe())

print("\n--- Missing Values Summary ---")
missing_values = df.isnull().sum()
print(missing_values[missing_values > 0])

# -------------------------------------------------------------
# Assignment 2: Handle Missing Data (Imputation)
# -------------------------------------------------------------
print("\n--- Handling Missing Values ---")
df_cleaned = df.copy()

# Fill missing Age with median value
age_median = df_cleaned['Age'].median()
df_cleaned['Age'] = df_cleaned['Age'].fillna(age_median)
print(f"Filled missing Age values with median: {age_median}")

# Fill missing Embarked with mode (most frequent port)
embarked_mode = df_cleaned['Embarked'].mode()[0]
df_cleaned['Embarked'] = df_cleaned['Embarked'].fillna(embarked_mode)
print(f"Filled missing Embarked values with mode: {embarked_mode}")

# Fill missing Cabin with 'Unknown'
df_cleaned['Cabin'] = df_cleaned['Cabin'].fillna('Unknown')

print("\nMissing values after imputation:")
print(df_cleaned[['Age', 'Embarked', 'Cabin']].isnull().sum())

# -------------------------------------------------------------
# Assignment 3: Categorical Variable Encoding
# -------------------------------------------------------------
print("\n--- Encoding Categorical Variables ---")

# 1. LabelEncoder for Sex column
le_sex = LabelEncoder()
df_cleaned['Sex_Encoded'] = le_sex.fit_transform(df_cleaned['Sex'])
print("Sex column encoded using LabelEncoder (male/female -> 1/0)")

# 2. OneHotEncoder for Embarked column
ohe = OneHotEncoder(sparse_output=False)
embarked_encoded = ohe.fit_transform(df_cleaned[['Embarked']])
embarked_df = pd.DataFrame(embarked_encoded, columns=[f'Embarked_{col}' for col in ohe.categories_[0]])

# Combine encoded features with main dataframe
df_final = pd.concat([df_cleaned, embarked_df], axis=1)

print("Embarked column encoded using OneHotEncoder")
print("Encoded DataFrame columns:\n", df_final.columns.tolist())

# -------------------------------------------------------------
# Save Cleaned Dataset to CSV
# -------------------------------------------------------------
output_filename = 'titanic_cleaned.csv'
df_final.to_csv(output_filename, index=False)
print(f"\nSuccessfully saved cleaned dataset to '{output_filename}'")

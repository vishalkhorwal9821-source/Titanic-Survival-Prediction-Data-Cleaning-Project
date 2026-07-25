# Titanic Age Distribution Visualizations
# Assignment / Mini Project 1

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Ensure images directory exists
os.makedirs('images', exist_ok=True)

# Load raw and cleaned datasets
df_raw = pd.read_csv('titanic.csv')
df_clean = pd.read_csv('titanic_cleaned.csv') if os.path.exists('titanic_cleaned.csv') else df_raw

# Set visualization style
sns.set_style('whitegrid')

# 1. Plot Age Distribution Before vs After Imputation
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
sns.histplot(df_raw['Age'].dropna(), kde=True, color='skyblue', bins=30)
plt.title('Original Age Distribution (Before Cleaning)')
plt.xlabel('Age')
plt.ylabel('Count')

plt.subplot(1, 2, 2)
sns.histplot(df_clean['Age'], kde=True, color='mediumseagreen', bins=30)
plt.title('Age Distribution (After Median Imputation)')
plt.xlabel('Age')
plt.ylabel('Count')

plt.tight_layout()
plt.savefig('images/age_distribution.png', dpi=300)
plt.close()
print("Saved images/age_distribution.png")

# 2. Plot Age Distribution by Survival Status & Pclass
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Age vs Survival
sns.histplot(data=df_clean, x='Age', hue='Survived', kde=True, palette='Set1', bins=30, ax=axes[0])
axes[0].set_title('Age Distribution by Survival Status (0 = Died, 1 = Survived)')
axes[0].set_xlabel('Age')

# Age vs Pclass Boxplot
sns.boxplot(data=df_clean, x='Pclass', y='Age', hue='Sex', palette='Set2', ax=axes[1])
axes[1].set_title('Age Distribution across Passenger Classes')
axes[1].set_xlabel('Passenger Class (Pclass)')

plt.tight_layout()
plt.savefig('images/titanic_data_cleaning_visualizations.png', dpi=300)
plt.close()
print("Saved images/titanic_data_cleaning_visualizations.png")

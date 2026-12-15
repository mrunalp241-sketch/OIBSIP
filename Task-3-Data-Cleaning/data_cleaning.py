import pandas as pd
import numpy as np

# Load Dataset

df = pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv")

# Display first 5 rows
print("Dataset Preview:")
print(df.head())

# Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# Column Names
print("\nColumn Names:")
print(df.columns)

# Dataset Information
print("\nDataset Information:")
df.info()
# Data Quality Report

print("\n========== DATA QUALITY REPORT ==========")

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nData Types:")
print(df.dtypes)

print("\nStatistical Summary:")
print(df.describe(include="all"))
# Handle Missing Values

df["Age"] = df["Age"].fillna(df["Age"].median())

df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

df["Cabin"] = df["Cabin"].fillna("Unknown")

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
# Remove Duplicate Rows

before_duplicates = df.duplicated().sum()

df = df.drop_duplicates()

after_duplicates = df.duplicated().sum()

print("\n========== DUPLICATE REMOVAL ==========")
print("Duplicates Found:", before_duplicates)
print("Duplicates Remaining:", after_duplicates)
print("Rows After Removing Duplicates:", len(df))
# Data Standardization

df["Sex"] = df["Sex"].str.strip().str.capitalize()

df["Name"] = df["Name"].str.strip()

df["Embarked"] = df["Embarked"].str.strip().str.upper()

print("\n========== STANDARDIZED DATA ==========")
print(df[["Name", "Sex", "Embarked"]].head())

print("\nStandardization Completed!")
# Outlier Detection using IQR

print("\n========== OUTLIER DETECTION ==========")

for column in ["Age", "Fare"]:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print(column, "Outliers:", len(outliers))

print("\nOutlier Detection Completed!")
# Data Type Correction

df["PassengerId"] = df["PassengerId"].astype(str)

df["Survived"] = df["Survived"].astype(int)

df["Pclass"] = df["Pclass"].astype(int)

df["Age"] = df["Age"].astype(float)

df["Fare"] = df["Fare"].astype(float)

print("\n========== CORRECTED DATA TYPES ==========")
print(df.dtypes)

print("\nData Type Correction Completed!")
# Before vs After Comparison

print("\n========== BEFORE VS AFTER CLEANING ==========")

print("Original Rows: 891")
print("Cleaned Rows:", len(df))

print("\nMissing Values After Cleaning:")
print(df.isnull().sum().sum())

print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())

print("\nTotal Columns:", df.shape[1])

print("\nData Cleaning Comparison Completed!")
# Save Cleaned Dataset

df.to_csv("cleaned_titanic_data.csv", index=False)

print("\n========== FINAL RESULT ==========")
print("Original Dataset Rows: 891")
print("Cleaned Dataset Rows:", len(df))
print("Total Columns:", df.shape[1])

print("\nCleaned Dataset Saved Successfully!")
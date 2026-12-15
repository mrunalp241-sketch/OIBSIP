# OASIS INFOBYTE – Task 3: Cleaning Data

## Project Overview
This project demonstrates data cleaning using Python and Pandas. The Titanic dataset is used to identify and handle missing values, remove duplicates, standardize data, detect outliers, and correct data types.

## Objective
To transform a messy dataset into a clean and analysis-ready dataset.

## Technologies Used
- Python
- Pandas
- NumPy
- VS Code

## Dataset
- Dataset Name: Titanic Dataset
- Source: [Titanic Dataset – GitHub](https://github.com/datasciencedojo/datasets)
- Original Records: 891
- Total Columns: 12

## Data Cleaning Steps

1. **Load Dataset:** Loaded the Titanic dataset using Pandas.
2. **Data Quality Report:** Checked missing values, duplicate records, data types, and statistical information.
3. **Missing Value Handling:**
   - Age: Filled missing values using median.
   - Embarked: Filled missing values using mode.
   - Cabin: Filled missing values with "Unknown".
4. **Duplicate Removal:** Identified and removed duplicate records.
5. **Data Standardization:** Standardized Sex, Name, and Embarked columns.
6. **Outlier Detection:** Detected outliers in Age and Fare using the IQR method. Outliers were retained for further analysis.
7. **Data Type Correction:** Corrected data types of PassengerId, Survived, Pclass, Age, and Fare.
8. **Before vs After Comparison:** Compared dataset records, missing values, and duplicate records.
9. **Save Cleaned Data:** Exported the cleaned dataset into a CSV file.

## Project Files

- `data_cleaning.py` – Python source code.
- `cleaned_titanic_data.csv` – Cleaned dataset.
- `README.md` – Project documentation.

## Output
The project generates a cleaned Titanic dataset ready for further data analysis.

## Conclusion
This project helped demonstrate practical data cleaning techniques using Python and Pandas. It improves data quality and prepares the dataset for further analysis.

---
**Project:** OASIS INFOBYTE Internship  
**Task:** Task 3 – Cleaning Data

import pandas as pd

# Load Dataset
df = pd.read_csv("retail_sales_dataset.csv")

# Display first 5 rows
print(df.head())

# Check dataset shape

print("Dataset Shape:", df.shape)

print("Total Rows:", df.shape[0])

print("Total Columns:", df.shape[1])

#
# Dataset Information

print("\nDataset Information:")

df.info()

# Statistical Summary

print("\nStatistical Summary:")
print(df.describe())

# Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Check Duplicate Records
print("Duplicate Records:")
print(df.duplicated().sum())

# Remove Duplicate Records

df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)

#Gender-wise Sales Analysis

gender_sales = df.groupby("Gender")["Total Amount"].sum()

print("\nGender-wise Sales Analysis:")
print(gender_sales)

#  Category-wise Sales Analysis

category_sales = df.groupby("Product Category")["Total Amount"].sum()

print("\nCategory-wise Sales Analysis:")
print(category_sales)
# Monthly Sales Analysis

df["Date"] = pd.to_datetime(df["Date"])

monthly_sales = df.groupby(
    df["Date"].dt.to_period("M")
)["Total Amount"].sum()

print("\nMonthly Sales Analysis:")
print(monthly_sales)


 #Customer Analysis

total_customers = df["Customer ID"].nunique()

average_purchase = df["Total Amount"].mean()

highest_purchase = df["Total Amount"].max()

print("\nCustomer Analysis:")
print("Total Unique Customers:", total_customers)
print("Average Purchase Amount:", average_purchase)
print("Highest Purchase Amount:", highest_purchase)

# : Gender-wise Sales Visualization

import matplotlib.pyplot as plt

gender_sales = df.groupby("Gender")["Total Amount"].sum()

gender_sales.plot(kind="bar")

plt.title("Gender-wise Sales Analysis")
plt.xlabel("Gender")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.savefig("gender_sales.png")
plt.show()

# : Category-wise Sales Visualization

category_sales = df.groupby("Product Category")["Total Amount"].sum()

category_sales.plot(kind="bar")

plt.title("Category-wise Sales Analysis")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.savefig("category_sales.png")

plt.show()

# : Monthly Sales Visualization

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.grid(True)
plt.savefig("monthly_sales.png")
plt.show()

# : Business Insights

print("\nBusiness Insights:")

print("Highest Sales Gender:", gender_sales.idxmax())

print("Top Selling Product Category:", category_sales.idxmax())

print("Best Sales Month:", monthly_sales.idxmax())

print("Total Sales:", df["Total Amount"].sum())

print("Total Customers:", df["Customer ID"].nunique())

# : Save Cleaned Dataset

df.to_csv("cleaned_retail_sales.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")

#  Top 5 Customers Analysis

customer_sales = df.groupby("Customer ID")["Total Amount"].sum()

top_customers = customer_sales.sort_values(ascending=False).head(5)

print("\nTop 5 Customers:")
print(top_customers)










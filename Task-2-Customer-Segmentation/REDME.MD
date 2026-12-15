# Customer Segmentation Analysis

## 1. Project Overview

Customer Segmentation Analysis is a Data Analytics and Machine Learning project. The main objective is to divide customers into different groups based on their purchasing behaviour.

This project uses RFM Analysis and K-Means Clustering to identify customer segments and understand customer value.

## 2. Project Objectives

- Understand customer purchasing behaviour.
- Identify valuable and loyal customers.
- Find customers who may stop purchasing.
- Improve customer retention.
- Support better business and marketing decisions.

## 3. Tools & Technologies

- Python
- Pandas
- Matplotlib
- Scikit-learn
- Excel
- Visual Studio Code

## 4. Dataset Information

**Dataset:** Online Retail Dataset

The dataset contains 541,909 transaction records and 8 columns.

Columns include:
- InvoiceNo
- StockCode
- Description
- Quantity
- InvoiceDate
- UnitPrice
- CustomerID
- Country

## 5. Data Cleaning

- Removed missing Customer IDs.
- Removed duplicate records.
- Removed cancelled invoices.
- Removed invalid quantities.
- Removed invalid unit prices.
- Created TotalPrice column.

## 6. RFM Analysis

RFM stands for:

- **Recency:** How recently a customer purchased.
- **Frequency:** How frequently a customer purchased.
- **Monetary:** How much money a customer spent.

## 7. Machine Learning Algorithm

**K-Means Clustering**

- Applied StandardScaler for feature scaling.
- Used the Elbow Method to study the number of clusters.
- Applied K-Means Clustering.
- Created 4 customer clusters.

## 8. Customer Segmentation Results

| Customer Segment | Number of Customers |
|---|---:|
| Regular Customers | 3054 |
| At Risk Customers | 1067 |
| Loyal Customers | 204 |
| High Value Customers | 13 |
| **Total** | **4338** |

## 9. Dashboard Visualizations

The dashboard contains 6 visualizations:

1. Monthly Sales Trend
2. Top 10 Countries by Sales
3. Customer Distribution by Cluster
4. Revenue by Cluster
5. Average Purchase Frequency
6. Recency vs Monetary Analysis

## 10. Dashboard

![Customer Segmentation Dashboard](customer_segmentation_dashboard.png)

## 11. Business Recommendations

- Provide special rewards to High Value Customers.
- Maintain relationships with Loyal Customers.
- Offer discounts to At Risk Customers.
- Improve customer engagement through targeted promotions.

## 12. Project Files

- `Online Retail.xlsx` – Dataset
- `customer_segmentation.py` – Python source code
- `customer_segmentation_results.csv` – Customer segmentation output
- `customer_segment_profile.csv` – Cluster summary
- `customer_segmentation_dashboard.png` – Final dashboard

## 13. Conclusion

This project successfully analyzed 4,338 customers and grouped them into 4 customer segments using RFM Analysis and K-Means Clustering.

The analysis helps businesses understand customer behaviour, identify valuable customers, improve customer retention, and make data-driven decisions.

**Project Status: Completed**

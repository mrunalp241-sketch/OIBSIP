
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_excel("Online Retail.xlsx")

print("\n========== DATASET PREVIEW ==========")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())


# ==========================================
# 2. DATA CLEANING
# ==========================================

df = df.dropna(subset=["CustomerID"])

df = df.drop_duplicates()

print("\n========== AFTER DATA CLEANING ==========")
print("Rows and Columns:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())


# ==========================================
# 3. REMOVE INVALID TRANSACTIONS
# ==========================================

df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

df = df[df["Quantity"] > 0]

df = df[df["UnitPrice"] > 0]

df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

print("\n========== VALID TRANSACTIONS ==========")
print("Total Records:", len(df))

print("\nFirst 5 Records:")
print(df.head())

print("\nQuantity Details:")
print(df[["Quantity", "UnitPrice", "CustomerID", "TotalPrice"]].head())


# ==========================================
# 4. RFM ANALYSIS
# ==========================================

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

snapshot_date = df["InvoiceDate"].max() + pd.DateOffset(days=1)

rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (snapshot_date - x.max()).days,
    "InvoiceNo": "nunique",
    "TotalPrice": "sum"
})

rfm.columns = ["Recency", "Frequency", "Monetary"]

print("\n========== RFM ANALYSIS ==========")
print(rfm.head())

print("\nRFM Summary:")
print(rfm.describe())


# ==========================================
# 5. FEATURE SCALING
# ==========================================

scaler = StandardScaler()

rfm_scaled = scaler.fit_transform(rfm)

rfm_scaled = pd.DataFrame(
    rfm_scaled,
    columns=["Recency", "Frequency", "Monetary"],
    index=rfm.index
)

print("\n========== SCALED RFM DATA ==========")
print(rfm_scaled.head())

print("\nScaled Data Summary:")
print(rfm_scaled.describe())


# ==========================================
# 6. ELBOW METHOD
# ==========================================

inertia = []

for k in range(1, 11):

    kmeans = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    kmeans.fit(rfm_scaled)

    inertia.append(kmeans.inertia_)


# ==========================================
# 7. K-MEANS CLUSTERING
# ==========================================

kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

rfm["Cluster"] = kmeans.fit_predict(rfm_scaled)

print("\n========== CUSTOMER SEGMENTS ==========")
print(rfm.head(10))

print("\nNumber of Customers in Each Cluster:")
print(rfm["Cluster"].value_counts().sort_index())


# ==========================================
# 8. CUSTOMER SEGMENT PROFILING
# ==========================================

cluster_profile = rfm.groupby("Cluster").agg({
    "Recency": "mean",
    "Frequency": "mean",
    "Monetary": "mean"
}).round(2)

print("\n========== CUSTOMER SEGMENT PROFILE ==========")
print(cluster_profile)


# ==========================================
# 9. CUSTOMER SEGMENT LABELS
# ==========================================

# Assign labels based on cluster performance

remaining = list(cluster_profile.index)

# Highest Recency = At Risk
at_risk = cluster_profile.loc[remaining, "Recency"].idxmax()
remaining.remove(at_risk)

# Highest Monetary = High Value
high_value = cluster_profile.loc[remaining, "Monetary"].idxmax()
remaining.remove(high_value)

# Highest Frequency = Loyal
loyal = cluster_profile.loc[remaining, "Frequency"].idxmax()
remaining.remove(loyal)

# Remaining cluster = Regular
regular = remaining[0]

segment_names = {
    at_risk: "At Risk Customers",
    high_value: "High Value Customers",
    loyal: "Loyal Customers",
    regular: "Regular Customers"
}

rfm["Segment"] = rfm["Cluster"].map(segment_names)


# ==========================================
# 10. CUSTOMER SEGMENTATION INSIGHTS
# ==========================================

print("\n========== CUSTOMER SEGMENTATION INSIGHTS ==========")

for cluster in sorted(segment_names):

    print(f"\nCluster {cluster}: {segment_names[cluster]}")

    if cluster == at_risk:
        print("Action: Send discount coupons and re-engagement emails.")

    elif cluster == high_value:
        print("Action: Provide premium offers and exclusive rewards.")

    elif cluster == loyal:
        print("Action: Give loyalty rewards and special offers.")

    else:
        print("Action: Encourage repeat purchases with promotional offers.")


# ==========================================
# 11. FINAL CUSTOMER RESULTS
# ==========================================

rfm_export = rfm.reset_index()

cluster_profile_export = cluster_profile.reset_index()

cluster_profile_export["Segment"] = (
    cluster_profile_export["Cluster"].map(segment_names)
)

print("\n========== FINAL CUSTOMER RESULTS ==========")
print(rfm_export.head(10).to_string(index=False))

print("\n========== FINAL CLUSTER PROFILE ==========")
print(cluster_profile_export.to_string(index=False))


# ==========================================
# 12. SAVE CSV FILES
# ==========================================

rfm_export.to_csv(
    "customer_segmentation_results.csv",
    index=False
)

cluster_profile_export.to_csv(
    "customer_segment_profile.csv",
    index=False
)

print("\nBoth CSV files saved successfully!")


# ==========================================
# 13. PROFESSIONAL CUSTOMER SEGMENTATION DASHBOARD
# ==========================================

fig, axes = plt.subplots(2, 3, figsize=(22, 14))

fig.suptitle(
    "CUSTOMER SEGMENTATION ANALYSIS DASHBOARD",
    fontsize=20,
    fontweight="bold"
)

# Graph 1: Monthly Sales Trend
monthly_sales = df.groupby(
    df["InvoiceDate"].dt.to_period("M")
)["TotalPrice"].sum()

axes[0, 0].plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)
axes[0, 0].set_title("Monthly Sales Trend")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Total Sales")
axes[0, 0].tick_params(axis="x", rotation=45)
axes[0, 0].grid(True)

# Graph 2: Top 10 Countries
country_sales = df.groupby("Country")["TotalPrice"].sum().nlargest(10)

axes[0, 1].barh(country_sales.index, country_sales.values)
axes[0, 1].set_title("Top 10 Countries by Sales")
axes[0, 1].set_xlabel("Total Sales")
axes[0, 1].invert_yaxis()

# Graph 3: Customer Distribution
cluster_counts = rfm["Cluster"].value_counts().sort_index()

axes[0, 2].pie(
    cluster_counts.values,
    labels=cluster_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
axes[0, 2].set_title("Customer Distribution by Cluster")

# Graph 4: Revenue by Cluster
cluster_revenue = rfm.groupby("Cluster")["Monetary"].sum()

axes[1, 0].bar(
    cluster_revenue.index.astype(str),
    cluster_revenue.values
)
axes[1, 0].set_title("Revenue by Cluster")
axes[1, 0].set_xlabel("Cluster")
axes[1, 0].set_ylabel("Total Revenue")

# Graph 5: Purchase Frequency
cluster_frequency = rfm.groupby("Cluster")["Frequency"].mean()

axes[1, 1].bar(
    cluster_frequency.index.astype(str),
    cluster_frequency.values
)
axes[1, 1].set_title("Average Purchase Frequency")
axes[1, 1].set_xlabel("Cluster")
axes[1, 1].set_ylabel("Average Frequency")

# Graph 6: Recency vs Monetary
scatter = axes[1, 2].scatter(
    rfm["Recency"],
    rfm["Monetary"],
    c=rfm["Cluster"],
    cmap="viridis",
    alpha=0.6
)
axes[1, 2].set_title("Recency vs Monetary")
axes[1, 2].set_xlabel("Recency")
axes[1, 2].set_ylabel("Monetary")
axes[1, 2].grid(True)

# Dashboard Layout
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.subplots_adjust(hspace=0.4, wspace=0.3)

# Save Dashboard
plt.savefig(
    "customer_segmentation_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

print("\nNew Dashboard saved successfully!")

plt.show()


# ==========================================
# 14. PROJECT COMPLETED
# ==========================================

print("\n====================================")
print(" CUSTOMER SEGMENTATION PROJECT DONE")
print("====================================")

print("Total Customers:", len(rfm))

print("Total Clusters:", rfm["Cluster"].nunique())

print("\nFinal Customer Distribution:")
print(rfm["Segment"].value_counts())

print("\nAll Results and Dashboard Saved Successfully!")

import os
print("Dashboard Location:", os.getcwd())
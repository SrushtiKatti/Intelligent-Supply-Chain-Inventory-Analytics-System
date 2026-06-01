import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(r"E:\Intelligent_Supply_Chain_Analytics\dataset\retail_store_inventory.csv")

# Show first 5 rows
print("\nFIRST 5 ROWS:")
print(df.head())

# # Dataset shape
print("\nDATASET SHAPE:")
print(df.shape)

# # Column names
print("\nCOLUMN NAMES:")
print(df.columns)

# # Dataset information
print("\nDATASET INFO:")
print(df.info())

# # Missing values check
print("\nMISSING VALUES:")
print(df.isnull().sum())


# Total units sold by category
category_sales = df.groupby("Category")["Units Sold"].sum().sort_values(ascending=False)


print("\nTOTAL UNITS SOLD BY CATEGORY:")
print(category_sales)

# Region-wise sales analysis
region_sales = df.groupby("Region")["Units Sold"].sum().sort_values(ascending=False)

print("\nREGION-WISE SALES:")
print(region_sales)


# Inventory risk analysis
inventory_risk = df[df["Inventory Level"] < (df["Units Sold"] + 20)]

print("\nINVENTORY RISK PRODUCTS:")
print(inventory_risk[["Product ID", "Category", "Region","Inventory Level", "Units Sold"]].head())

print(df[["Inventory Level", "Units Sold"]].describe())

# Inventory utilization analysis
df["Inventory Utilization"] = (
    df["Units Sold"] / df["Inventory Level"]
) * 100

# High inventory risk products
high_risk = df[df["Inventory Utilization"] > 80]

print("\nHIGH INVENTORY UTILIZATION PRODUCTS:")
print(high_risk[["Product ID", "Category", "Region","Inventory Level", "Units Sold","Inventory Utilization"]].head())

# Smart inventory recommendations

print("\nSMART INVENTORY RECOMMENDATIONS:\n")

for index, row in high_risk.head(5).iterrows():

    utilization = row["Inventory Utilization"]

    if utilization > 95:
        status = "URGENT RESTOCK REQUIRED"

    elif utilization > 85:
        status = "Increase Inventory Soon"

    else:
        status = "Monitor Inventory"

    print(f"""
Product ID: {row['Product ID']}
Category: {row['Category']}
Region: {row['Region']}
Inventory Utilization: {utilization:.2f}%
Recommendation: {status}
""")

# Category sales visualization
plt.figure(figsize=(10,5))
category_sales.plot(kind="bar")

plt.title("Total Units Sold by Category")
plt.xlabel("Category")
plt.ylabel("Units Sold")

plt.xticks(rotation=0)

plt.savefig(r"E:\Intelligent_Supply_Chain_Analytics\outputs\category_sales.png",dpi=300,bbox_inches="tight")
plt.show()

# Risk level classification using NumPy

df["Risk Level"] = np.where(
    df["Inventory Utilization"] > 90,
    "High Risk",
    np.where(
        df["Inventory Utilization"] > 70,
        "Medium Risk",
        "Low Risk"
    )
)

print("\nRISK LEVEL ANALYSIS:")
print(df[["Product ID", "Inventory Utilization", "Risk Level"]].head(10))

#Discount impact on sales

discount_sales = df.groupby("Discount")["Units Sold"].mean()

print("\nAVERAGE SALES BASED ON DISCOUNT:")
print(discount_sales)

# Seasonal sales analysis

season_sales = df.groupby("Seasonality")["Units Sold"].sum().sort_values(ascending=False)

print("\nSEASON-WISE SALES:")
print(season_sales)

#visualization of discount impact on sales
plt.figure(figsize=(8,5))

discount_sales.plot(kind="bar")

plt.title("Average Sales by Discount")
plt.xlabel("Discount Percentage")
plt.ylabel("Average Units Sold")

plt.xticks(rotation=0)

plt.savefig(r"E:\Intelligent_Supply_Chain_Analytics\outputs\discount_impact.png",dpi=300,bbox_inches="tight")
plt.show()

# visualization of seasonal sales

plt.figure(figsize=(8,5))

season_sales.plot(kind="bar")

plt.title("Season-wise Sales")
plt.xlabel("Season")
plt.ylabel("Units Sold")

plt.xticks(rotation=0)

plt.savefig(r"E:\Intelligent_Supply_Chain_Analytics\outputs\season_sales.png",dpi=300,bbox_inches="tight")
plt.show()

#Duplicate check

print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

# Save cleaned dataset

df.to_csv(r"E:\Intelligent_Supply_Chain_Analytics\dataset\cleaned_inventory_data.csv",index=False)

print("\nCLEANED DATASET SAVED SUCCESSFULLY")


print("\nAI BUSINESS RECOMMENDATIONS:\n")

top_category = category_sales.idxmax()
top_region = region_sales.idxmax()

print(f"Increase inventory allocation for {top_category} category.")
print(f"Prioritize stock distribution in {top_region} region.")
print("Maintain higher safety stock during Autumn season.")
print("Monitor products classified as High Risk.")

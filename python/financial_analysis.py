import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# FINANCIAL PERFORMANCE ANALYTICS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "financial_data.csv"

OUTPUT_DIR = BASE_DIR / "screenshots"

OUTPUT_DIR.mkdir(exist_ok=True)

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv(DATA_PATH)

# Remove unwanted spaces in column names
df.columns = df.columns.str.strip()

print("=" * 60)
print("FINANCIAL PERFORMANCE ANALYTICS")
print("=" * 60)

print("\nDataset Shape")
print(df.shape)

print("\nColumns")
print(df.columns.tolist())

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Rows")
print(df.duplicated().sum())

# ==========================================
# DATA CLEANING
# ==========================================

df = df.drop_duplicates()

numeric_columns = [
    "Units Sold",
    "Manufacturing Price",
    "Sale Price",
    "Gross Sales",
    "Discounts",
    "Sales",
    "COGS",
    "Profit"
]

for col in numeric_columns:

    df[col] = (
        df[col]
        .astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("$", "", regex=False)
    )

    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

    df[col] = df[col].fillna(
        df[col].median()
    )

df["Date"] = pd.to_datetime(df["Date"])

# ==========================================
# BUSINESS KPIs
# ==========================================

total_sales = df["Sales"].sum()

total_profit = df["Profit"].sum()

total_cogs = df["COGS"].sum()

average_sales = df["Sales"].mean()

average_profit = df["Profit"].mean()

print("\nBusiness KPIs")

print(f"Total Sales : ${total_sales:,.2f}")

print(f"Total Profit : ${total_profit:,.2f}")

print(f"Total COGS : ${total_cogs:,.2f}")

print(f"Average Sales : ${average_sales:,.2f}")

print(f"Average Profit : ${average_profit:,.2f}")

# ==========================================
# BAR CHART FUNCTION
# ==========================================

def save_bar(series, title, filename):

    plt.figure(figsize=(10,5))

    series.plot(kind="bar")

    plt.title(title)

    plt.tight_layout()

    plt.savefig(
        OUTPUT_DIR / filename
    )

    plt.close()
    # ==========================================
# SALES BY COUNTRY
# ==========================================

country_sales = (
    df.groupby("Country")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

save_bar(
    country_sales,
    "Sales by Country",
    "sales_by_country.png"
)

# ==========================================
# PROFIT BY COUNTRY
# ==========================================

country_profit = (
    df.groupby("Country")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

save_bar(
    country_profit,
    "Profit by Country",
    "profit_by_country.png"
)

# ==========================================
# SALES BY PRODUCT
# ==========================================

product_sales = (
    df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

save_bar(
    product_sales,
    "Sales by Product",
    "sales_by_product.png"
)

# ==========================================
# SALES BY SEGMENT
# ==========================================

segment_sales = (
    df.groupby("Segment")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

save_bar(
    segment_sales,
    "Sales by Segment",
    "sales_by_segment.png"
)

# ==========================================
# PROFIT BY SEGMENT
# ==========================================

segment_profit = (
    df.groupby("Segment")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

save_bar(
    segment_profit,
    "Profit by Segment",
    "profit_by_segment.png"
)

# ==========================================
# MONTHLY SALES
# ==========================================

monthly_sales = (
    df.groupby("Month Name")["Sales"]
    .sum()
)

month_order = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

monthly_sales = monthly_sales.reindex(month_order)

plt.figure(figsize=(12,5))

monthly_sales.plot(
    marker="o"
)

plt.title("Monthly Sales Trend")

plt.xlabel("Month")

plt.ylabel("Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "monthly_sales.png"
)

plt.close()

# ==========================================
# DISCOUNT BAND
# ==========================================

discount = (
    df["Discount Band"]
    .value_counts()
)

save_bar(
    discount,
    "Discount Band Distribution",
    "discount_band.png"
)

# ==========================================
# GROSS SALES DISTRIBUTION
# ==========================================

plt.figure(figsize=(8,5))

df["Gross Sales"].hist(
    bins=25
)

plt.title("Gross Sales Distribution")

plt.xlabel("Gross Sales")

plt.ylabel("Transactions")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "gross_sales_distribution.png"
)

plt.close()
# ==========================================
# PROFIT DISTRIBUTION
# ==========================================

plt.figure(figsize=(8,5))

df["Profit"].hist(
    bins=25
)

plt.title("Profit Distribution")

plt.xlabel("Profit")

plt.ylabel("Transactions")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "profit_distribution.png"
)

plt.close()

# ==========================================
# UNITS SOLD DISTRIBUTION
# ==========================================

plt.figure(figsize=(8,5))

df["Units Sold"].hist(
    bins=25
)

plt.title("Units Sold Distribution")

plt.xlabel("Units Sold")

plt.ylabel("Transactions")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "units_sold_distribution.png"
)

plt.close()

# ==========================================
# TOP PRODUCTS BY PROFIT
# ==========================================

top_products = (
    df.groupby("Product")["Profit"]
      .sum()
      .sort_values(ascending=False)
)

save_bar(
    top_products,
    "Top Products by Profit",
    "top_products_profit.png"
)

# ==========================================
# YEAR-WISE SALES
# ==========================================

year_sales = (
    df.groupby("Year")["Sales"]
      .sum()
      .sort_index()
)

plt.figure(figsize=(8,5))

year_sales.plot(
    kind="bar"
)

plt.title("Year-wise Sales")

plt.xlabel("Year")

plt.ylabel("Sales")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "year_sales.png"
)

plt.close()

# ==========================================
# YEAR-WISE PROFIT
# ==========================================

year_profit = (
    df.groupby("Year")["Profit"]
      .sum()
      .sort_index()
)

plt.figure(figsize=(8,5))

year_profit.plot(
    kind="bar"
)

plt.title("Year-wise Profit")

plt.xlabel("Year")

plt.ylabel("Profit")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "year_profit.png"
)

plt.close()

# ==========================================
# PROFIT MARGIN
# ==========================================

profit_margin = (
    total_profit / total_sales
) * 100

# ==========================================
# EXECUTIVE SUMMARY
# ==========================================

print("\n" + "=" * 60)
print("EXECUTIVE FINANCIAL SUMMARY")
print("=" * 60)

print(f"Total Sales           : ${total_sales:,.2f}")
print(f"Total Profit          : ${total_profit:,.2f}")
print(f"Total COGS            : ${total_cogs:,.2f}")
print(f"Average Sales         : ${average_sales:,.2f}")
print(f"Average Profit        : ${average_profit:,.2f}")
print(f"Profit Margin         : {profit_margin:.2f}%")

print("\nTop Countries by Sales")
print(country_sales.head())

print("\nTop Products by Sales")
print(product_sales.head())

print("\nTop Segments by Sales")
print(segment_sales.head())

print("\nTop Products by Profit")
print(top_products.head())

print("\nSUCCESS ✓")
print("Charts saved successfully in the screenshots folder.")
print("=" * 60)
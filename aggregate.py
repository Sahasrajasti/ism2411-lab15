#yes bc each chart ha sa title, axise labeled and a reasonable chart type which explains showing and easier to understand the data so someone unfamiliar should be bale to understand it
# The SOuth region generated $605,454.95 in revenue, which was 28.61% above the avergae regional revenue of $470,758.98
#December had the highest revenue at $199,684.11, which was 26.48% above the average monthly revenue of $157,883.43.
#The average order revenue was $409.32, while the median was $144.99. This shows that the distribution is right-skewed because the mean is significantly higher than the median.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Exercise 1: Revenue by Region
print("--- Exercise 1 ---")

df = pd.read_csv("lab15/data/clean_sales.csv")

revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()
revenue_by_region = revenue_by_region.sort_values( by="revenue", ascending=False)
print(revenue_by_region)
plt.figure(figsize=(8, 5))
plt.bar(revenue_by_region["region"], revenue_by_region["revenue"],
        color="steelblue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# Exercise 2: Monthly Revenue Trend
print("--- Exercise 2 ---")

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()

average_revenue = monthly_revenue["revenue"].mean()

peak_month = monthly_revenue.loc[
    monthly_revenue["revenue"].idxmax()
]

percentage_above_average = (
    (peak_month["revenue"] - average_revenue)
    / average_revenue
) * 100

print(monthly_revenue)
print("Average monthly revenue:", round(average_revenue, 2))
print("Peak month:", int(peak_month["month"]))
print("Peak revenue:", round(peak_month["revenue"], 2))
print("Percentage above average:", round(percentage_above_average, 2), "%")

plt.figure(figsize=(9, 5))

plt.plot(
    monthly_revenue["month"],
    monthly_revenue["revenue"],
    marker="o",
    color="steelblue"
)

plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()
# Exercise 3: Order Size Distribution
print("--- Exercise 3 ---")

plt.figure(figsize=(8,5))
plt.hist(df["revenue"], bins= 20, color="steelblue", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()
median_revenue = df["revenue"].median()
mean_revenue = df["revenue"].mean()
print("Median Order Size:", round(median_revenue, 2))
print("Mean Order Size:" , round(mean_revenue,2))
# Exercise 4: Revenue by Product Category
print("--- Exercise 4 ---")

revenue_by_category = df.groupby("product_category")["revenue"].sum().reset_index()
revenue_by_category.sort_values(by="revenue", ascending=False)
print(revenue_by_category)
plt.figure(figsize=(9,5))
plt.bar(revenue_by_category["product_category"], revenue_by_category["revenue"], color="seagreen")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()
# Exercise 5: Seaborn Revenue by Region
print("--- Exercise 5 ---")

plt.figure(figsize=(8,5))
sns.barplot(data=revenue_by_region, x="region", y="revenue", color="steelblue")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region_seaborn.png")
plt.show()

print("--- Exercise 6 ---")

region_stats = df.groupby("region").agg(total_revenue=("revenue", "sum"), order_count=("revenue", "count")).reset_index()
region_stats["average_order_value"] = region_stats["total_revenue"] / region_stats["order_count"]
print(region_stats)

most_orders = region_stats.loc[region_stats["order_count"].idxmax()]
highest_average = region_stats.loc[region_stats["average_order_value"].idxmax()]

print("Region with the most orders:", most_orders["region"])
print("Region with the highest average order value:", highest_average["region"])

# The region with the most orders was South.
# The region with the highest average order value was North.

print("--- Exercise 7 ---")




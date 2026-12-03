import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read labelled sales values
n = int(input())

labels = []
sales = []

for _ in range(n):
    label, value = input().split()
    labels.append(label)
    sales.append(float(value))

# Create a DataFrame while preserving input order
df = pd.DataFrame({
    "Label": labels,
    "Sales": sales
})

# Display total sales and the first label with the highest sales
total_sales = df["Sales"].sum()
highest_index = df["Sales"].idxmax()

print(f"Total Sales: {total_sales:.2f}")
print("Highest Sales Label:", df.loc[highest_index, "Label"])
print(f"Highest Sales: {df.loc[highest_index, 'Sales']:.2f}")

# Matplotlib line chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png", dpi=150)
plt.close()

# Seaborn bar chart. Explicit category order preserves the input order.
plt.figure(figsize=(8, 5))
sns.barplot(
    data=df,
    x="Label",
    y="Sales",
    order=labels,
    hue="Label",
    hue_order=labels,
    legend=False
)
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png", dpi=150)
plt.close()

print("Charts saved successfully.")

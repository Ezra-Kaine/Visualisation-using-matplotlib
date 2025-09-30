import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Company Sales Data.csv")

plt.figure(figsize=(10,6))
for col in ["facecream", "facewash", "toothpaste", "bathingsoap", "shampoo", "moisturizer"]:
    plt.plot(df["month_number"], df[col], marker="o", label=col)
plt.xlabel("Month")
plt.ylabel("Sales units")
plt.title("Monthly Sales Trend of Products")
plt.legend()
plt.grid(True)
plt.show()

plt.figure(figsize=(8,5))
plt.bar(df["month_number"], df["toothpaste"], color="orange")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.title("Toothpaste Sales per Month")
plt.show()

plt.figure(figsize=(10,6))
products = ["facecream", "facewash", "toothpaste", "bathingsoap", "shampoo", "moisturizer"]
plt.bar(df["month_number"], df[products[0]])
bottom_val = df[products[0]]
for product in products[1:]:
    plt.bar(df["month_number"], df[product], bottom=bottom_val)
    bottom_val += df[product]
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.title("Stacked Bar Chart of All Products")
plt.legend(products)
plt.show()

plt.figure(figsize=(8,5))
plt.hist(df["total_profit"], bins=6, color="skyblue", edgecolor="black")
plt.xlabel("Profit Range")
plt.ylabel("Frequency")
plt.title("Distribution of Total Profit")
plt.show()

plt.figure(figsize=(8,5))
plt.scatter(df["total_units"], df["total_profit"], color="green")
plt.xlabel("Total Units Sold")
plt.ylabel("Total Profit")
plt.title("Units vs Profit")
plt.show()

plt.figure(figsize=(7,7))
yearly_sales = df[products].sum()
plt.pie(yearly_sales, labels=products, autopct='%1.1f%%', startangle=90)
plt.title("Yearly Sales Share by Product")
plt.show()

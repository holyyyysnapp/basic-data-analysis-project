import pandas as pd
import matplotlib.pyplot as plt

# load dataset
data = pd.read_csv("dataset.csv")

# calculate total revenue per product
data["total"] = data["price"] * data["quantity"]

print(data)

print("Total revenue:", data["total"].sum())

# create chart
plt.bar(data["product"], data["total"])
plt.title("Revenue per Product")
plt.xlabel("Product")
plt.ylabel("Revenue")

plt.show()
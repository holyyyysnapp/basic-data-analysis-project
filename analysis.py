import pandas as pd
import matplotlib.pyplot as plt



data = {
    "product": ["Bread", "Cake", "Coffee", "Donut"],
    "sales": [300, 600, 500, 200]
}

df = pd.DataFrame(data)

print(df)
print("Total Sales:", df["sales"].sum())
df.plot(x="product", y="sales", kind="bar")

plt.show()
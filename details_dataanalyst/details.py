import pandas as pd 
import matplotlib.pyplot as plt

df=pd.read_csv("sale.csv")

print(df)
      
sale_sum=df["sales"].sum()
sale_max=df["sales"].max()
sale_min=df["sales"].min()
avg_sale=df.groupby("product")["sales"].mean()

print("sum: ",sale_sum)
print("maximum: ",sale_max)
print("mininum: ",sale_min)
print("average",avg_sale)


plt.title("Product-wise Average Sale Analysis",fontsize=14)
plt.xlabel("product",fontsize=13)
plt.ylabel("average sale",fontsize=13)
avg_sale.plot(kind="bar",color="skyblue",figsize=(8,5))
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()

bars = avg_sale.plot(kind="bar", color="#1e6297")
for bar in bars.patches:
    value = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2,
             value + 500,
             f"₹{int(value):,}",
             ha="center", va="bottom", fontsize=10)

plt.tight_layout()

plt.show()
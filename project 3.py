import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_excel("Month expense tracker.xlsx")
print(df)

print("\n monthly total by date")
monthly_total=df.groupby("date")["amount"].sum()
print(monthly_total)

print("\n monthly total by category")
monthly_total=df.groupby("category")["amount"].sum()
print(monthly_total)

print("highest_spending:")
highest_spending=df.groupby("date")["amount"].max()
print(highest_spending)

df.plot(x="category",y="amount",kind="pie",title="Spending by category(line)")
plt.show()
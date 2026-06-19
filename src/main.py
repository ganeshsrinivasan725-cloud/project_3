import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("../data/sales_data.csv")

print(df)
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)
df["Total"] = df["Quantity"] * df["Price"]

print(df)
total = df["Total"].sum()

print("Total Revenue:", total)
report = df.groupby("Category")["Total"].sum()

print(report)
report.to_excel("../output/report.xlsx")
report.plot(kind="bar")

plt.show()
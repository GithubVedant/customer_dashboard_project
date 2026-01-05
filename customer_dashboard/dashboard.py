
import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("D:\customer_dashboard_project\customer_dashboard\customer_data.csv")

os.makedirs("charts", exist_ok=True)

plt.figure()
df["segment"].value_counts().plot(kind="bar")
plt.title("Customers by Segment")
plt.savefig("charts/segment_count.png")

plt.figure()
df["age"].plot(kind="hist", bins=10)
plt.title("Age Distribution")
plt.savefig("charts/age_distribution.png")

plt.figure()
df["country"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Customers by Country")
plt.ylabel("")
plt.savefig("charts/country_distribution.png")

summary = {
    "Total Customers": [len(df)],
    "Average Age": [df["age"].mean()],
    "Unique Countries": [df["country"].nunique()],
    "Unique Segments": [df["segment"].nunique()]
}

summary_df = pd.DataFrame(summary)
summary_df.to_excel("report.xlsx", index=False)

print("Dashboard generated successfully!")

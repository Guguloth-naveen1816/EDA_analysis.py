import pandas as pd
import numpy as np
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("C:/Users/GUGULOTH/OneDrive/Documents/TASK2/Electric_Vehicle_Cleaned.csv")

df.columns = (
    df.columns
    .str.strip()
    .str.replace(" ", "_", regex=False)
    .str.replace("-", "_", regex=False)
    .str.replace("/", "_", regex=False)
)

print("Columns:")
print(df.columns.tolist())

df["Vehicle_Age"] = 2026 - df["Vehicle_Year"]

print("="*60)
print("DATASET INFORMATION")
print("="*60)

print("Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDescriptive Statistics:")
print(df.describe())

conn = sqlite3.connect("EV_Database.db")

df.to_sql(
    "EV_DATA",
    conn,
    if_exists="replace",
    index=False
)

print("\nDatabase Created Successfully!")

query1 = """
SELECT Vehicle_Make,
COUNT(*) AS Total_Registrations
FROM EV_DATA
GROUP BY Vehicle_Make
ORDER BY Total_Registrations DESC
LIMIT 10;
"""
top_manufacturers = pd.read_sql_query(query1, conn)

print("\nTop Manufacturers")
print(top_manufacturers)

query2 = """
SELECT Primary_Customer_State,
COUNT(*) AS Registrations
FROM EV_DATA
GROUP BY Primary_Customer_State
ORDER BY Registrations DESC;
"""
top_states = pd.read_sql_query(query2, conn)

print("\nTop States")
print(top_states.head())

query3 = """
SELECT Type,
COUNT(*) AS Total
FROM EV_DATA
GROUP BY Type;
"""
ev_types = pd.read_sql_query(query3, conn)

print("\nEV Types")
print(ev_types)

query4 = """
SELECT Primary_Customer_City,
COUNT(*) AS Registrations
FROM EV_DATA
GROUP BY Primary_Customer_City
ORDER BY Registrations DESC
LIMIT 10;
"""
top_cities = pd.read_sql_query(query4, conn)

print("\nTop Cities")
print(top_cities)

query5 = """
SELECT Vehicle_Model,
COUNT(*) AS Total
FROM EV_DATA
GROUP BY Vehicle_Model
ORDER BY Total DESC
LIMIT 10;
"""

top_models = pd.read_sql_query(query5, conn)

print("\nTop Models")
print(top_models)

query6 = """
SELECT Vehicle_Category,
COUNT(*) AS Total
FROM EV_DATA
GROUP BY Vehicle_Category
ORDER BY Total DESC;
"""

vehicle_categories = pd.read_sql_query(query6, conn)

print("\nVehicle Categories")
print(vehicle_categories)

query7 = """
SELECT Vehicle_Year,
COUNT(*) AS Registrations
FROM EV_DATA
GROUP BY Vehicle_Year
ORDER BY Vehicle_Year;
"""

year_registrations = pd.read_sql_query(query7, conn)

print("\nVehicle Year Registrations")
print(year_registrations.head())

plt.figure(figsize=(10,5))
plt.plot(
    year_registrations["Vehicle_Year"],
    year_registrations["Registrations"],
    marker="o"
)
plt.title("EV Registration Trend by Vehicle Year")
plt.xlabel("Vehicle Year")
plt.ylabel("Registrations")
plt.grid(True)
plt.tight_layout()
plt.savefig("1_EV_Registration_Trend.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close();

plt.figure(figsize=(10,5))
plt.bar(
    top_manufacturers["Vehicle_Make"],
    top_manufacturers["Total_Registrations"]
)
plt.title("Top 10 EV Manufacturers")
plt.xlabel("Manufacturer")
plt.ylabel("Registrations")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("2_Top_10_EV_Manufacturers.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

plt.figure(figsize=(10,5))
plt.barh(
    top_cities["Primary_Customer_City"],
    top_cities["Registrations"]
)
plt.title("Top 10 Cities by EV Registrations")
plt.xlabel("Registrations")
plt.ylabel("City")
plt.tight_layout()
plt.savefig("3_Top_10_Cities_EV_Registrations.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

plt.figure(figsize=(8,8))
plt.pie(
    ev_types["Total"],
    labels=ev_types["Type"],
    autopct="%1.1f%%"
)
plt.title("EV Type Distribution")
plt.tight_layout()
plt.savefig("4_EV_Type_Distribution.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

plt.figure(figsize=(10,5))
plt.hist(df["Vehicle_Age"], bins=20)
plt.title("Vehicle Age Distribution")
plt.xlabel("Vehicle Age")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("5_Vehicle_Age_Distribution.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

plt.figure(figsize=(8,4))
sns.boxplot(x=df["Vehicle_Age"])
plt.title("Vehicle Age Boxplot")
plt.tight_layout()
plt.savefig("6_Vehicle_Age_Boxplot.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

plt.figure(figsize=(10,5))
sns.countplot(
    y=df["Vehicle_Category"],
    order=df["Vehicle_Category"].value_counts().index
)
plt.title("Vehicle Category Distribution")
plt.tight_layout()
plt.savefig("7_Vehicle_Category_Distribution.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

plt.figure(figsize=(8,6))

numeric_df = df.select_dtypes(include=np.number)

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("8_Correlation_Heatmap.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

plt.figure(figsize=(10,5))
plt.scatter(
    df["Vehicle_Year"],
    df["Vehicle_Age"]
)
plt.title("Vehicle Year vs Vehicle Age")
plt.xlabel("Vehicle Year")
plt.ylabel("Vehicle Age")
plt.tight_layout()
plt.savefig("9_Vehicle_Year_vs_Vehicle_Age.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

year_counts = (
    df["Vehicle_Year"]
    .value_counts()
    .sort_index()
)

year_counts.plot(
    kind="area",
    alpha=0.4
)

plt.title("EV Growth Area Chart")
plt.xlabel("Vehicle Year")
plt.ylabel("Registrations")
plt.tight_layout()
plt.savefig("10_EV_Growth_Area_Chart.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

conn.close()

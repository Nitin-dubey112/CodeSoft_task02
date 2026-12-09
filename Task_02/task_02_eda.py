import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
# Import pandas library
import pandas as pd

# Load cleaned dataset
data = pd.read_csv("../task_02/cleaned_customers.csv")

# Display first five rows
print("First 5 Rows:")
print(data.head())

# Dataset information
print("\nDataset Information:")
print(data.info())

# Descriptive statistics
print("\nDescriptive Statistics:")
print(data.describe())

# Average customer age
print("\nAverage Customer Age:")
print(data["Age"].mean())

# Average purchase amount
print("\nAverage Purchase Amount:")
print(data["Purchase_Amount"].mean())

# Highest purchase amount
print("\nHighest Purchase Amount:")
print(data["Purchase_Amount"].max())

# Lowest purchase amount
print("\nLowest Purchase Amount:")
print(data["Purchase_Amount"].min())
# Number of customers in each city
print("\nCustomers in Each City:")
print(data["City"].value_counts())

# Number of customers by gender
print("\nCustomers by Gender:")
print(data["Gender"].value_counts())

# Average purchase amount by city
print("\nAverage Purchase by City:")
print(data.groupby("City")["Purchase_Amount"].mean())

# Average purchase amount by gender
print("\nAverage Purchase by Gender:")
print(data.groupby("Gender")["Purchase_Amount"].mean())
# Detect outliers using IQR method

Q1 = data["Purchase_Amount"].quantile(0.25)
Q3 = data["Purchase_Amount"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = data[
    (data["Purchase_Amount"] < lower_limit) |
    (data["Purchase_Amount"] > upper_limit)
]

print("\nOutliers in Purchase Amount:")
print(outliers)

print("\nTotal Outliers:")
print(len(outliers))
# City-wise customer count

city_counts = data["City"].value_counts()

plt.bar(city_counts.index, city_counts.values)

plt.title("Customers by City")
plt.xlabel("City")
plt.ylabel("Number of Customers")

plt.xticks(rotation=45)

# Save graph as image
plt.savefig("city_customers.png", dpi=300, bbox_inches="tight")

plt.close()

print("City graph saved successfully!")
# Gender-wise customer count

gender_counts = data["Gender"].value_counts()

plt.bar(gender_counts.index, gender_counts.values)

plt.title("Customers by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")

plt.savefig("gender_customers.png", dpi=300, bbox_inches="tight")

plt.close()

print("Gender graph saved successfully!")
# Purchase Amount Distribution

plt.hist(data["Purchase_Amount"], bins=5, edgecolor="black",linewidth=1.2)

plt.title("Purchase Amount Distribution")
plt.xlabel("Purchase Amount")
plt.ylabel("Number of Customers")

plt.savefig("purchase_distribution.png", dpi=300, bbox_inches="tight")

plt.close()

print("Purchase distribution graph saved successfully!")
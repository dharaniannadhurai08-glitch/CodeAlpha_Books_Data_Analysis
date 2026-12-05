
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("../books_dataset.csv", encoding="utf-8-sig")

# Clean price column
df["Price"] = (
    df["Price"]
    .str.replace("Â", "", regex=False)
    .str.replace("£", "", regex=False)
    .astype(float)
)

# Set visualization style
sns.set_style("whitegrid")

# 1. Rating Distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Rating", order=[
    "One", "Two", "Three", "Four", "Five"
])
plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.savefig("rating_distribution.png")
plt.show()

# 2. Price Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Price"], bins=20, kde=True)
plt.title("Book Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Frequency")
plt.savefig("price_distribution.png")
plt.show()

# 3. Availability Distribution
plt.figure(figsize=(7, 5))
df["Availability"].value_counts().plot(
    kind="bar"
)
plt.title("Book Availability")
plt.xlabel("Availability")
plt.ylabel("Number of Books")
plt.savefig("availability_distribution.png")
plt.show()

# 4. Rating vs Price
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Rating", y="Price",
            order=["One", "Two", "Three", "Four", "Five"])
plt.title("Book Price by Rating")
plt.xlabel("Rating")
plt.ylabel("Price (£)")
plt.savefig("rating_vs_price.png")
plt.show()

print("All visualizations created successfully!")

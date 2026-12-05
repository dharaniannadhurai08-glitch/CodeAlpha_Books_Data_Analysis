
import pandas as pd

# Load dataset
df = pd.read_csv("../books_dataset.csv")

# Display first 5 records
print("First 5 Records:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe(include="all"))

# Convert price into numeric values
df["Price"] = (
    df["Price"]
    .str.replace("Â", "", regex=False)
    .str.replace("£", "", regex=False)
    .astype(float)
)

# Price Analysis
print("\nPRICE ANALYSIS")
print("Average Price:", df["Price"].mean())
print("Maximum Price:", df["Price"].max())
print("Minimum Price:", df["Price"].min())

# Rating Analysis
print("\nRATING DISTRIBUTION")
print(df["Rating"].value_counts())

# Availability Analysis
print("\nAVAILABILITY DISTRIBUTION")
print(df["Availability"].value_counts())

# Most expensive book
print("\nMOST EXPENSIVE BOOK")
print(df.loc[df["Price"].idxmax(), "Book Name"])

# Cheapest book
print("\nCHEAPEST BOOK")
print(df.loc[df["Price"].idxmin(), "Book Name"])

print("\nEDA Analysis Completed Successfully!")

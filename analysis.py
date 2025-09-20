# ============================================
# Assignment: Data Analysis & Visualization
# Using Pandas, Matplotlib, and Seaborn
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================
# Task 1: Load and Explore Dataset
# ==========================
try:
    # Load dataset (example: Iris dataset from seaborn)
    df = sns.load_dataset('iris')  # Replace with pd.read_csv("your_file.csv") if using a CSV
    print("✅ Dataset loaded successfully!")
except FileNotFoundError:
    print("❌ Error: Dataset file not found.")
except Exception as e:
    print(f"❌ An error occurred: {e}")

# Display first 5 rows
print("\nFirst 5 rows of the dataset:")
print(df.head())

# Check dataset info
print("\nDataset info:")
print(df.info())

# Check missing values
print("\nMissing values per column:")
print(df.isnull().sum())

# Clean dataset (drop missing values if any)
df = df.dropna()
print("\n✅ Cleaned dataset (after dropping missing values)")


# ==========================
# Task 2: Basic Data Analysis
# ==========================
print("\nSummary statistics:")
print(df.describe())

# Group by species and calculate mean petal length
grouped = df.groupby("species")["petal_length"].mean()
print("\nAverage petal length per species:")
print(grouped)

# Interesting finding
max_species = grouped.idxmax()
print(f"\n🔍 Species with longest average petal length: {max_species}")


# ==========================
# Task 3: Data Visualization
# ==========================
sns.set(style="whitegrid")

# 1. Line Chart (Petal Length Trend)
plt.figure(figsize=(8,5))
plt.plot(df.index, df["petal_length"], label="Petal Length", color="blue")
plt.title("Petal Length Trend")
plt.xlabel("Index")
plt.ylabel("Petal Length")
plt.legend()
plt.show()

# 2. Bar Chart (Average Petal Length by Species)
plt.figure(figsize=(8,5))
grouped.plot(kind="bar", color="skyblue")
plt.title("Average Petal Length by Species")
plt.xlabel("Species")
plt.ylabel("Avg Petal Length")
plt.show()

# 3. Histogram (Sepal Length Distribution)
plt.figure(figsize=(8,5))
plt.hist(df["sepal_length"], bins=15, color="orange", edgecolor="black")
plt.title("Distribution of Sepal Length")
plt.xlabel("Sepal Length")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter Plot (Sepal Length vs Petal Length)
plt.figure(figsize=(8,5))
plt.scatter(df["sepal_length"], df["petal_length"], c="green", alpha=0.6, edgecolors="black")
plt.title("Sepal Length vs Petal Length")
plt.xlabel("Sepal Length")
plt.ylabel("Petal Length")
plt.show()



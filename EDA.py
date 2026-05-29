import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

pd.set_option('display.max_columns', None)
sns.set_style("whitegrid")

import argparse
import os
import sys
import csv




def load_dataset(explicit_path=None):
    candidates = []
    if explicit_path:
        candidates.append(explicit_path)
   
    candidates.extend([
        "quotes.csv",
        "data.csv",
        "dataset.csv",
    ])

    for p in candidates:
        if not p:
            continue
        if os.path.exists(p):
            return pd.read_csv(p)

    existing_csvs = [f for f in os.listdir(".") if f.lower().endswith(".csv")]
    if existing_csvs:
        # Deterministic fallback: use the first CSV found.
        fallback = sorted(existing_csvs)[0]
        print(f"[WARN] No candidate CSVs found. Falling back to: {fallback}")
        return pd.read_csv(fallback)
    try:
        scraper_path = os.path.join(os.path.dirname(__file__), "Webscrapping.py")
        if os.path.exists(scraper_path):
            print("[INFO] No CSV found. Running Webscrapping.py to generate quotes.csv...")
            import subprocess
            result = subprocess.run([sys.executable, scraper_path], capture_output=True, text=True)
            if result.returncode != 0:
                print("[WARN] Webscrapping.py failed. stderr:")
                print(result.stderr)
            # Try to load quotes.csv after scraping.
            if os.path.exists("quotes.csv"):
                return pd.read_csv("quotes.csv")
    except Exception as e:
        print(f"[WARN] Auto-scrape fallback failed: {e}")

    raise FileNotFoundError(
        "No input CSV found. Tried: "
        + ", ".join([c for c in candidates if c])
        + ". Also found no .csv files in this folder, and auto-scraping failed or is unavailable." 
    )

parser = argparse.ArgumentParser(description="Exploratory Data Analysis (EDA)")
parser.add_argument("--input", type=str, default=None, help="Path to a CSV file")
args = parser.parse_args()

df = load_dataset(args.input)

print("\n================= EDA QUESTIONS =================")

questions = [
    "1. What is the purpose of this dataset?",
    "2. What does each row represent?",
    "3. Which columns are numerical or categorical?",
    "4. Are there missing values?",
    "5. Are there duplicate records?",
    "6. Are there outliers in numerical columns?",
    "7. Which variables are strongly related?",
    "8. What patterns or trends exist?",
    "9. Is the dataset balanced?",
    "10. Are there anomalies or unusual values?"
]

for q in questions:
    print(q)

print("\n================= FIRST 5 ROWS =================")
print(df.head())

print("\n================= LAST 5 ROWS =================")
print(df.tail())

print("\n================= DATASET SHAPE =================")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n================= COLUMN NAMES =================")
print(df.columns.tolist())

print("\n================= DATA TYPES =================")
print(df.dtypes)

print("\n================= DATASET INFO =================")
print(df.info())

print("\n================= NUMERICAL SUMMARY =================")
print(df.describe())

print("\n================= COMPLETE SUMMARY =================")
print(df.describe(include='all'))

print("\n================= MISSING VALUES =================")

missing_values = df.isnull().sum()
print(missing_values)

print("\n================= MISSING VALUE PERCENTAGE =================")

missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage)

plt.figure(figsize=(12, 6))
sns.heatmap(df.isnull(), cbar=False, cmap='viridis')
plt.title("Missing Values Heatmap")
plt.show()


print("\n================= DUPLICATE RECORDS =================")

duplicates = df.duplicated().sum()
print("Duplicate Rows:", duplicates)

df = df.drop_duplicates()

print("Shape After Removing Duplicates:", df.shape)

print("\n================= CATEGORICAL ANALYSIS =================")

categorical_cols = df.select_dtypes(include='object').columns

for col in categorical_cols:
    print(f"\nColumn: {col}")
    print(df[col].value_counts())

for col in categorical_cols:
    plt.figure(figsize=(8, 4))
    df[col].value_counts().head(10).plot(kind='bar')
    plt.title(f"Top Categories in {col}")
    plt.xlabel(col)
    plt.ylabel("Count")
    plt.xticks(rotation=45)
    plt.show()


print("\n================= NUMERICAL ANALYSIS =================")

numeric_cols = df.select_dtypes(include=np.number).columns

for col in numeric_cols:
    print(f"\nStatistics for {col}")
    print("Mean:", df[col].mean())
    print("Median:", df[col].median())
    print("Mode:", df[col].mode()[0])
    print("Standard Deviation:", df[col].std())
    print("Minimum:", df[col].min())
    print("Maximum:", df[col].max())


print("\n================= DISTRIBUTION PLOTS =================")

if len(numeric_cols) == 0:
    print("[SKIP] No numeric columns available for distribution plots.")
else:
    for col in numeric_cols:
        plt.figure(figsize=(8, 4))
        sns.histplot(df[col], kde=True)
        plt.title(f"Distribution of {col}")
        plt.xlabel(col)
        plt.ylabel("Frequency")
        plt.show()



print("\n================= OUTLIER DETECTION =================")

if len(numeric_cols) == 0:
    print("[SKIP] No numeric columns available for outlier detection.")
else:
    for col in numeric_cols:
        plt.figure(figsize=(8, 4))
        sns.boxplot(x=df[col])
        plt.title(f"Boxplot of {col}")
        plt.show()



print("\n================= CORRELATION MATRIX =================")

correlation_matrix = df.corr(numeric_only=True)

print(correlation_matrix)

plt.figure(figsize=(12, 8))
sns.heatmap(correlation_matrix,
            annot=True,
            cmap='coolwarm',
            fmt='.2f')

plt.title("Correlation Heatmap")
plt.show()


print("\n================= PAIRPLOT =================")

if len(numeric_cols) == 0:
    print("[SKIP] No numeric columns available for pairplot.")
else:
    sns.pairplot(df[numeric_cols])
    plt.show()



print("\n================= TREND ANALYSIS =================")

for col in numeric_cols:
    plt.figure(figsize=(10, 4))
    plt.plot(df[col])
    plt.title(f"Trend of {col}")
    plt.xlabel("Index")
    plt.ylabel(col)
    plt.show()


print("\n================= ANOMALY DETECTION =================")

for col in numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[
        (df[col] < lower_bound) |
        (df[col] > upper_bound)
    ]

    print(f"{col}: {len(outliers)} outliers")


print("\n================= DATA BALANCE CHECK =================")

for col in categorical_cols:
    print(f"\nClass Distribution for {col}")
    print(df[col].value_counts(normalize=True) * 100)


print("\n================= FINAL EDA INSIGHTS =================")

print("""
EDA Completed Successfully!

Key Areas Covered:
✔ Data Structure
✔ Data Types
✔ Missing Values
✔ Duplicate Records
✔ Statistical Summary
✔ Categorical Analysis
✔ Numerical Analysis
✔ Distribution Analysis
✔ Outlier Detection
✔ Correlation Analysis
✔ Trend Analysis
✔ Anomaly Detection

Next Step:
Proceed to Data Visualization or Machine Learning.
""")


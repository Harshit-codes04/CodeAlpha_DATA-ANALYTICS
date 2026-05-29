
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

pd.set_option('display.max_columns', None)
sns.set_style("whitegrid")

df = pd.read_csv("your_dataset.csv")

print("\n================ DATA OVERVIEW ================")

print(df.head())

print("\nDataset Shape:", df.shape)

print("\nColumns:")
print(df.columns)

 
# 4. IDENTIFY COLUMN TYPES
 
numeric_cols = df.select_dtypes(include=np.number).columns
categorical_cols = df.select_dtypes(include='object').columns

print("\nNumerical Columns:")
print(numeric_cols)

print("\nCategorical Columns:")
print(categorical_cols)

 
# VISUALIZATION SECTION
 

 
# 5. HISTOGRAMS
 
print("\n================ HISTOGRAMS ================")

for col in numeric_cols:
    plt.figure(figsize=(8, 4))

    sns.histplot(df[col], kde=True)

    plt.title(f"Histogram of {col}")
    plt.xlabel(col)
    plt.ylabel("Frequency")

    plt.show()

 
# 6. BOXPLOTS
 
print("\n================ BOXPLOTS ================")

for col in numeric_cols:
    plt.figure(figsize=(8, 4))

    sns.boxplot(x=df[col])

    plt.title(f"Boxplot of {col}")

    plt.show()

 
# 7. COUNT PLOTS
 
print("\n================ COUNT PLOTS ================")

for col in categorical_cols:
    plt.figure(figsize=(10, 5))

    sns.countplot(x=df[col])

    plt.title(f"Count Plot of {col}")

    plt.xticks(rotation=45)

    plt.show()

 
# 8. BAR CHARTS
 
print("\n================ BAR CHARTS ================")

for col in categorical_cols:
    plt.figure(figsize=(10, 5))

    df[col].value_counts().head(10).plot(kind='bar')

    plt.title(f"Top Categories in {col}")

    plt.xlabel(col)
    plt.ylabel("Count")

    plt.xticks(rotation=45)

    plt.show()

 
# 9. PIE CHARTS
 
print("\n================ PIE CHARTS ================")

for col in categorical_cols:
    plt.figure(figsize=(7, 7))

    df[col].value_counts().head(5).plot(
        kind='pie',
        autopct='%1.1f%%'
    )

    plt.title(f"Pie Chart of {col}")

    plt.ylabel("")

    plt.show()

 
# 10. LINE CHARTS
 
print("\n================ LINE CHARTS ================")

for col in numeric_cols:
    plt.figure(figsize=(10, 5))

    plt.plot(df[col])

    plt.title(f"Line Chart of {col}")

    plt.xlabel("Index")
    plt.ylabel(col)

    plt.show()

 
# 11. SCATTER PLOTS
 
print("\n================ SCATTER PLOTS ================")

if len(numeric_cols) >= 2:

    for i in range(len(numeric_cols) - 1):

        x_col = numeric_cols[i]
        y_col = numeric_cols[i + 1]

        plt.figure(figsize=(8, 5))

        sns.scatterplot(x=df[x_col], y=df[y_col])

        plt.title(f"{x_col} vs {y_col}")

        plt.xlabel(x_col)
        plt.ylabel(y_col)

        plt.show()

 
# 12. CORRELATION HEATMAP
 
print("\n================ HEATMAP ================")

correlation_matrix = df.corr(numeric_only=True)

plt.figure(figsize=(12, 8))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap='coolwarm',
    fmt='.2f'
)

plt.title("Correlation Heatmap")

plt.show()

 
# 13. PAIRPLOT
 
print("\n================ PAIRPLOT ================")

sns.pairplot(df[numeric_cols])

plt.show()

 
# 14. KDE PLOTS
 
print("\n================ KDE PLOTS ================")

for col in numeric_cols:
    plt.figure(figsize=(8, 4))

    sns.kdeplot(df[col], fill=True)

    plt.title(f"KDE Plot of {col}")

    plt.xlabel(col)

    plt.show()

 
# 15. VIOLIN PLOTS
 
print("\n================ VIOLIN PLOTS ================")

for col in numeric_cols:
    plt.figure(figsize=(8, 4))

    sns.violinplot(x=df[col])

    plt.title(f"Violin Plot of {col}")

    plt.show()

 
# 16. AREA PLOTS
 
print("\n================ AREA PLOTS ================")

if len(numeric_cols) > 0:

    df[numeric_cols].head(20).plot.area(figsize=(12, 6))

    plt.title("Area Plot")

    plt.xlabel("Index")
    plt.ylabel("Values")

    plt.show()

 
# 17. STACKED BAR CHART
 
print("\n================ STACKED BAR CHART ================")

if len(categorical_cols) >= 2:

    cross_tab = pd.crosstab(
        df[categorical_cols[0]],
        df[categorical_cols[1]]
    )

    cross_tab.plot(
        kind='bar',
        stacked=True,
        figsize=(10, 6)
    )

    plt.title(
        f"{categorical_cols[0]} vs {categorical_cols[1]}"
    )

    plt.xlabel(categorical_cols[0])
    plt.ylabel("Count")

    plt.xticks(rotation=45)

    plt.show()

 
# 18. DATA STORY / INSIGHTS
 
print("\n================ DATA STORY INSIGHTS ================")

print("""
Visualization Summary:

✔ Histograms show feature distributions
✔ Boxplots detect outliers
✔ Count plots analyze categories
✔ Scatter plots show relationships
✔ Heatmaps reveal correlations
✔ Line charts identify trends
✔ Pie charts show proportions
✔ KDE plots display density distributions

These visualizations help in:
- Understanding data patterns
- Detecting anomalies
- Supporting decision making
- Building dashboards and reports
""")


print("\n================ SAVING SAMPLE PLOT ================")

if len(numeric_cols) > 0:

    plt.figure(figsize=(8, 4))

    sns.histplot(df[numeric_cols[0]], kde=True)

    plt.title(f"Histogram of {numeric_cols[0]}")

    plt.savefig("sample_visualization.png")

    plt.show()

    print("Visualization saved as sample_visualization.png")

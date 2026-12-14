
import pandas as pd
import numpy as np


def perform_eda():

    # Load cleaned dataset
    df = pd.read_csv("cleaned_students.csv")

    print("\n========== EXPLORATORY DATA ANALYSIS ==========")

    # 1. Dataset overview
    print("\n1. DATASET OVERVIEW")
    print("Dataset Shape:", df.shape)
    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nDataset Information:")
    df.info()

    # 2. Statistical summary
    print("\n2. STATISTICAL SUMMARY")
    print(df.describe().round(2))

    # 3. Unique values
    print("\n3. UNIQUE VALUES")
    for column in df.columns:
        print(column, ":", df[column].nunique())

    # 4. Missing values
    print("\n4. MISSING VALUE REPORT")
    missing = df.isnull().sum()
    print(missing)
    print("Total Missing Values:", missing.sum())

    # 5. Subject-wise statistics
    subjects = ["Math", "Python", "Statistics", "DBMS", "English"]

    print("\n5. SUBJECT-WISE STATISTICS")

    for subject in subjects:
        print("\nSubject:", subject)
        print("Mean:", round(df[subject].mean(), 2))
        print("Median:", round(df[subject].median(), 2))
        print("Mode:", df[subject].mode().iloc[0])
        print("Variance:", round(df[subject].var(), 2))
        print("Standard Deviation:", round(df[subject].std(), 2))

    # 6. Correlation
    print("\n6. CORRELATION MATRIX")

    correlation_columns = [
        "Study_Hours_Per_Week",
        "Attendance_Pct",
        "Average"
    ]

    print(df[correlation_columns].corr().round(2))

    # 7. Covariance
    print("\n7. COVARIANCE MATRIX")
    print(df[correlation_columns].cov().round(2))

    # 8. Percentiles
    print("\n8. AVERAGE MARKS PERCENTILES")

    print(
        df["Average"].quantile(
            [0.25, 0.50, 0.75, 0.90]
        ).round(2)
    )

    # 9. IQR outlier detection
    print("\n9. OUTLIER DETECTION USING IQR")

    for column in subjects + ["Study_Hours_Per_Week"]:
        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)

        IQR = Q3 - Q1

        lower_limit = Q1 - 1.5 * IQR
        upper_limit = Q3 + 1.5 * IQR

        outliers = df[
            (df[column] < lower_limit) |
            (df[column] > upper_limit)
        ]

        print("\nColumn:", column)
        print("Lower Limit:", round(lower_limit, 2))
        print("Upper Limit:", round(upper_limit, 2))
        print("Outlier Count:", len(outliers))

    # 10. Department analysis
    print("\n10. DEPARTMENT-WISE ANALYSIS")

    print(
        df.groupby("Department")["Average"]
        .agg(["count", "mean", "min", "max"])
        .round(2)
    )

    # 11. Section analysis
    print("\n11. SECTION-WISE ANALYSIS")

    print(
        df.groupby("Section")["Average"]
        .mean()
        .round(2)
    )

    # 12. Gender analysis
    print("\n12. GENDER-WISE ANALYSIS")

    print(
        df.groupby("Gender")["Average"]
        .agg(["count", "mean"])
        .round(2)
    )

    print("\n========== EDA COMPLETED SUCCESSFULLY ==========")


if __name__ == "__main__":
    perform_eda()


import pandas as pd


def load_student_data():

    # Step 1: Load original dataset
    df = pd.read_csv("student_performance.csv")

    print("========== ORIGINAL DATASET ==========")
    print(df.head())
    print("\nOriginal Dataset Shape:", df.shape)

    # Step 2: Check missing values
    print("\nMissing Values Before Cleaning:")
    print(df.isnull().sum())

    # Step 3: Check duplicate rows
    print("\nDuplicate Rows:", df.duplicated().sum())

    # Step 4: Remove duplicate rows
    df = df.drop_duplicates().copy()

    print("\nAfter Removing Duplicates:")
    print("Dataset Shape:", df.shape)
    print("Duplicate Rows:", df.duplicated().sum())

    # Step 5: Clean Gender column
    df["Gender"] = df["Gender"].astype("string").str.strip().str.title()
    df["Gender"] = df["Gender"].fillna("Unknown")

    # Step 6: Fill missing numerical values using median
    numerical_columns = [
        "Attendance_Pct",
        "Study_Hours_Per_Week",
        "Math",
        "Python",
        "Statistics",
        "DBMS",
        "English"
    ]

    for column in numerical_columns:
        df[column] = df[column].fillna(df[column].median())

    # Step 7: Fill missing categorical values
    categorical_columns = [
        "Parental_Education",
        "Extracurricular"
    ]

    for column in categorical_columns:
        df[column] = df[column].fillna("Unknown")

    # Step 8: Convert Exam_Date into datetime format
    df["Exam_Date"] = pd.to_datetime(
        df["Exam_Date"],
        format="%d-%m-%Y",
        errors="coerce"
    )

    # Step 9: Check missing values after cleaning
    print("\n========== AFTER CLEANING ==========")
    print("\nMissing Values After Cleaning:")
    print(df.isnull().sum())

    # Step 10: Save cleaned dataset
    df.to_csv("cleaned_students.csv", index=False)

    print("\nCleaned Dataset Shape:", df.shape)
    print("Cleaned dataset saved successfully!")

    return df


if __name__ == "__main__":
    df = load_student_data()


import pandas as pd
import json


def analyze_students():

    # Load cleaned dataset
    df = pd.read_csv("cleaned_students.csv")

    print("\n========== STUDENT PERFORMANCE ANALYSIS ==========")

    # Subject columns
    subjects = ["Math", "Python", "Statistics", "DBMS", "English"]

    # Calculate total marks
    df["Total_Marks"] = df[subjects].sum(axis=1)

    # Calculate average marks
    df["Average"] = df[subjects].mean(axis=1).round(2)

    # Grade calculation
    def calculate_grade(avg):

        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"

    df["Grade"] = df["Average"].apply(calculate_grade)

    # Pass or Fail
    df["Result"] = df[subjects].ge(40).all(axis=1).map(
        {True: "Pass", False: "Fail"}
    )

    # Save updated dataset
    df.to_csv("cleaned_students.csv", index=False)

    # 1. Total students
    print("\nTotal Students:", len(df))

    # 2. Top 10 students
    print("\n========== TOP 10 STUDENTS ==========")

    top_10 = df.nlargest(10, "Total_Marks")

    print(
        top_10[
            ["Student_ID", "Name", "Department",
             "Total_Marks", "Average", "Grade"]
        ].to_string(index=False)
    )

    # 3. Department-wise average
    print("\n========== DEPARTMENT-WISE AVERAGE ==========")

    department_avg = df.groupby("Department")["Average"].mean().round(2)

    print(department_avg)

    # 4. Grade distribution
    print("\n========== GRADE DISTRIBUTION ==========")

    grade_distribution = df["Grade"].value_counts().sort_index()

    print(grade_distribution)

    # 5. Result distribution
    print("\n========== RESULT DISTRIBUTION ==========")

    result_distribution = df["Result"].value_counts()

    print(result_distribution)

    # 6. Subject-wise average
    print("\n========== SUBJECT-WISE AVERAGE ==========")

    subject_average = df[subjects].mean().round(2)

    print(subject_average)

    # 7. Save JSON summary
    summary = {
        "total_students": int(len(df)),

        "average_marks": round(float(df["Average"].mean()), 2),

        "highest_average": round(float(df["Average"].max()), 2),

        "lowest_average": round(float(df["Average"].min()), 2),

        "department_average": {
            str(key): round(float(value), 2)
            for key, value in department_avg.items()
        },

        "grade_distribution": {
            str(key): int(value)
            for key, value in grade_distribution.items()
        },

        "result_distribution": {
            str(key): int(value)
            for key, value in result_distribution.items()
        },

        "subject_average": {
            str(key): round(float(value), 2)
            for key, value in subject_average.items()
        }
    }

    with open("summary.json", "w") as file:
        json.dump(summary, file, indent=4)

    print("\nSummary JSON created successfully!")
    print("Saved as summary.json")

    print("\n========== ANALYSIS COMPLETED ==========")


if __name__ == "__main__":
    try:
        analyze_students()

    except FileNotFoundError:
        print("Error: cleaned_students.csv not found!")

    except Exception as error:
        print("An error occurred:", error)

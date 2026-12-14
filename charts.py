
import pandas as pd
import matplotlib

# Use non-interactive backend to save dashboard
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path


def create_dashboard():

    # Get project folder
    project_folder = Path(__file__).resolve().parent

    # Dataset and output paths
    file_path = project_folder / "cleaned_students.csv"
    output_path = project_folder / "dashboard.png"

    # Check dataset
    if not file_path.exists():
        print("ERROR: cleaned_students.csv not found!")
        return

    # Load dataset
    df = pd.read_csv(file_path)

    print("Dataset loaded successfully!")
    print("Total students:", len(df))

    # Convert exam date
    df["Exam_Date"] = pd.to_datetime(
        df["Exam_Date"],
        errors="coerce"
    )

    # Create dashboard
    fig, axes = plt.subplots(2, 3, figsize=(18, 11))

    fig.suptitle(
        "STUDENT PERFORMANCE ANALYSIS DASHBOARD",
        fontsize=18,
        fontweight="bold"
    )

    # 1. Department-wise average marks
    department_avg = df.groupby("Department")["Average"].mean()

    axes[0, 0].bar(
        department_avg.index,
        department_avg.values
    )

    axes[0, 0].set_title("Department-wise Average Marks")
    axes[0, 0].set_ylabel("Average Marks")
    axes[0, 0].tick_params(axis="x", rotation=30)

    # 2. Average marks distribution
    axes[0, 1].hist(
        df["Average"].dropna(),
        bins=10,
        edgecolor="black"
    )

    axes[0, 1].set_title("Average Marks Distribution")
    axes[0, 1].set_xlabel("Average Marks")
    axes[0, 1].set_ylabel("Number of Students")

    # 3. Study hours vs average marks
    axes[0, 2].scatter(
        df["Study_Hours_Per_Week"],
        df["Average"],
        alpha=0.6
    )

    axes[0, 2].set_title("Study Hours vs Average Marks")
    axes[0, 2].set_xlabel("Study Hours Per Week")
    axes[0, 2].set_ylabel("Average Marks")

    # 4. Subject-wise marks distribution
    subjects = ["Math", "Python", "Statistics", "DBMS", "English"]

    axes[1, 0].boxplot(
        [df[subject].dropna() for subject in subjects],
        tick_labels=subjects
    )

    axes[1, 0].set_title("Subject-wise Marks Distribution")
    axes[1, 0].set_ylabel("Marks")

    # 5. Grade distribution
    grade_counts = df["Grade"].value_counts().sort_index()

    axes[1, 1].pie(
        grade_counts.values,
        labels=grade_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    axes[1, 1].set_title("Grade Distribution")

    # 6. Average marks by exam date
    date_avg = (
        df.dropna(subset=["Exam_Date"])
        .groupby("Exam_Date")["Average"]
        .mean()
        .sort_index()
    )

    axes[1, 2].plot(
        date_avg.index,
        date_avg.values,
        marker="o"
    )

    axes[1, 2].set_title("Average Marks by Exam Date")
    axes[1, 2].set_xlabel("Exam Date")
    axes[1, 2].set_ylabel("Average Marks")
    axes[1, 2].tick_params(axis="x", rotation=45)

    # Adjust dashboard layout
    plt.tight_layout(rect=[0, 0, 1, 0.95])

    # Save dashboard
    try:
        fig.savefig(
            output_path,
            dpi=300,
            bbox_inches="tight"
        )

        plt.close(fig)

        print("\nDashboard created successfully!")
        print("Saved location:", output_path)
        print("File exists:", output_path.exists())

    except Exception as error:
        print("Dashboard saving error:", error)
        plt.close(fig)


if __name__ == "__main__":
    create_dashboard()

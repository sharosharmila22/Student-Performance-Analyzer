
import pandas as pd


# Load analyzed student data
df = pd.read_csv("cleaned_students.csv")


# Five sample student records using dictionaries
student_records = df.head(5).to_dict("records")


# Tuple: subject names
subjects = ("Math", "Python", "Statistics", "DBMS", "English")


# Set: unique departments
departments = set(df["Department"].dropna())


# Function 1: Search student by ID
def search_student():

    student_id = input("Enter Student ID: ").strip().upper()

    result = df[
        df["Student_ID"].astype(str).str.strip().str.upper()
        == student_id
    ]

    if not result.empty:
        print("\nStudent Details:")
        print(result.to_string(index=False))
    else:
        print("Student ID not found!")


# Function 2: Display top 10 students
def show_top_students():

    top_students = df.sort_values(
        by="Average",
        ascending=False
    ).head(10)

    print("\nTOP 10 STUDENTS")
    print(top_students[
        ["Student_ID", "Name", "Department", "Average", "Grade"]
    ].to_string(index=False))


# Function 3: Department-wise student count
def department_count():

    print("\nDEPARTMENT-WISE STUDENT COUNT")
    print(df["Department"].value_counts())


# Function 4: Display Python concepts
def show_python_concepts():

    # String methods
    student_name = str(df.iloc[0]["Name"])

    print("\nSTRING METHODS")
    print("Original Name:", student_name)
    print("Uppercase:", student_name.upper())
    print("Lowercase:", student_name.lower())
    print("Title Case:", student_name.title())

    # List comprehension
    student_names = [str(name) for name in df["Name"].head(5)]

    print("\nLIST COMPREHENSION")
    print(student_names)

    # Tuple
    print("\nSUBJECTS TUPLE")
    print(subjects)

    # Set
    print("\nUNIQUE DEPARTMENTS SET")
    print(departments)

    # Dictionary records
    print("\nFIVE SAMPLE STUDENT RECORDS")
    for student in student_records:
        print(student)


# Main menu
def main():

    while True:

        print("\n================================")
        print(" STUDENT PERFORMANCE ANALYZER")
        print("================================")
        print("1. Search Student by ID")
        print("2. View Top 10 Students")
        print("3. Department-wise Student Count")
        print("4. View Python Concepts")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            search_student()

        elif choice == "2":
            show_top_students()

        elif choice == "3":
            department_count()

        elif choice == "4":
            show_python_concepts()

        elif choice == "5":
            print("Thank you for using Student Performance Analyzer!")
            break

        else:
            print("Invalid choice! Please enter 1 to 5.")


if __name__ == "__main__":
    main()

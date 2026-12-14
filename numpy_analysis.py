
import numpy as np
import pandas as pd


def numpy_analysis():

    # Load cleaned student data
    df = pd.read_csv("cleaned_students.csv")

    # Select five subject columns
    subjects = ["Math", "Python", "Statistics", "DBMS", "English"]

    # Convert subject marks into NumPy array
    marks = df[subjects].to_numpy(dtype=float)

    print("========== NUMPY ANALYSIS ==========")

    # 1. Display array
    print("\nFirst 5 Students Marks:")
    print(marks[:5])

    # 2. Shape and dimensions
    print("\nArray Shape:", marks.shape)
    print("Number of Dimensions:", marks.ndim)

    # 3. Reshape
    print("\nReshaped First 10 Students:")
    print(marks[:10].reshape(5, 10))

    # 4. Subject-wise average
    print("\nSubject-wise Average:")
    print(np.mean(marks, axis=0))

    # 5. Student-wise average
    print("\nFirst 5 Student Averages:")
    print(np.mean(marks[:5], axis=1))

    # 6. Maximum and minimum marks
    print("\nMaximum Marks:", np.max(marks))
    print("Minimum Marks:", np.min(marks))

    # 7. Broadcasting - add 5 grace marks
    grace_marks = np.minimum(marks + 5, 100)

    print("\nMarks After Adding 5 Grace Marks:")
    print(grace_marks[:5])

    print("\nNumPy Analysis Completed!")


if __name__ == "__main__":
    numpy_analysis()

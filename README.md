# 🎓 Student Performance Analyzer

## 📌 Project Overview

The **Student Performance Analyzer** is a Python-based data analysis project designed to analyze student academic performance using Python, NumPy, Pandas, and Matplotlib.

The project focuses on understanding student performance, identifying factors that influence academic results, handling missing values, detecting outliers, and generating meaningful insights through Exploratory Data Analysis (EDA) and data visualization.

This project demonstrates fundamental concepts of Python programming, Object-Oriented Programming (OOP), data preprocessing, statistical analysis, and visualization.

## 🎯 Objectives

- Analyze students' academic performance across different subjects.
- Clean and preprocess raw student datasets.
- Identify missing values, duplicate records, and outliers.
- Analyze department-wise student performance.
- Understand the relationship between attendance and academic marks.
- Explore how study hours and internet access relate to student performance.
- Identify students who may be at academic risk.
- Generate visual reports and meaningful insights.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| NumPy | Numerical computations |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| Jupyter Notebook | Interactive development |
| VS Code | Code editor |

## 📂 Project Structure

```text
Student_Performance_Analyzer/
│
├── student_performance.csv
├── department_info.csv
├── cleaned_students.csv
├── department_performance.csv
├── grade_distribution.csv
│
├── Student_Performance_Analyzer.ipynb
│
├── student.py
├── loader.py
├── analysis.py
├── eda.py
├── numpy_analysis.py
├── charts.py
├── main.py
│
├── dashboard.png
├── summary.json
├── Student_Performance_Report.pdf
│
├── requirements.txt
└── README.md
```

## 📊 Dataset Description

The project uses two datasets:

**1. Student Performance Dataset**

Contains student-related information such as:

- Student details
- Gender
- Department
- Attendance percentage
- Study hours per week
- Parental education
- Extracurricular activities
- Internet access
- Subject-wise marks

**2. Department Information Dataset**

Contains department details, including:

- Department name
- Head of department
- Department grade

## ⚙️ Project Implementation

### Part 1 – Dataset Understanding
- Loaded datasets using Pandas.
- Examined the first five records.
- Checked dataset dimensions and data types.
- Identified important columns.

### Part 2 – Data Preprocessing
- Identified and handled missing values.
- Removed duplicate records.
- Detected and corrected unusual values.
- Prepared a cleaned dataset for analysis.

### Part 3 – NumPy Analysis
- Performed numerical calculations.
- Calculated minimum, maximum, and average values.
- Analyzed subject-wise

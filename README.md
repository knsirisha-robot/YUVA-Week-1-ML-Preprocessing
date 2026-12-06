# YUVA Internship – Week 1
## Python for Machine Learning and Data Preprocessing

### 1. Project Overview
This project is part of my Week 1 YUVA internship task. The objective is to understand the fundamentals of Python for Machine Learning and learn how to prepare raw datasets for analysis and machine learning applications.

I created and processed a sample student performance dataset using Python, Pandas, NumPy and Scikit-learn.

### 2. Dataset Description
The sample dataset contains student information, including:
- Student
- Age
- Study Hours
- Attendance
- City
- Marks

The original dataset contained missing values and a duplicate record.

### 3. Data Preprocessing Steps

**Step 1: Loading the dataset**
- Loaded the CSV dataset using Pandas.
- Examined its rows, columns and structure.

**Step 2: Handling missing values**
- Identified missing values using `isnull()`.
- Filled missing numerical values using the mean.

**Step 3: Removing duplicates**
- Identified duplicate records using `duplicated()`.
- Removed duplicate rows using `drop_duplicates()`.

**Step 4: Categorical Encoding**
- Converted the City column into numerical columns using one-hot encoding.
- Used Pandas `get_dummies()`.

**Step 5: Normalization**
- Applied MinMaxScaler to Age, Study Hours and Attendance.
- Scaled these numerical features to a common range of 0 to 1.

### 4. Exploratory Data Analysis (EDA)
Performed basic statistical analysis using Pandas.

Results:
- Average Marks: 72
- Highest Marks: 95
- Examined relationships between Study Hours, Attendance and Marks using correlation.

### 5. Final Output
The processed dataset was exported as:

`student_data_cleaned.csv`

The final dataset contains 5 records after removing the duplicate row and includes the encoded and normalized features.

### 6. Tools and Libraries Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Google Colab
- GitHub

### 7. What I Learned
Through this project, I learned how to:
- Understand datasets and their structure.
- Identify and handle missing values.
- Detect and remove duplicate records.
- Convert categorical data into numerical data.
- Normalize numerical features.
- Perform basic exploratory data analysis.
- Export processed datasets as CSV files.
- Maintain and document a coding project using GitHub.

### 8. Project Files
- `data_preprocessing.py` – Python program.
- `student_data.csv` – Original sample dataset.
- `student_data_cleaned.csv` – Processed dataset.
- `README.md` – Project documentation.

### 9. Conclusion
This project helped me understand the importance of data preprocessing in Machine Learning. I gained practical experience in using Python libraries to clean, transform and analyse a dataset. It also introduced me to maintaining a technical project using GitHub.

This is my first practical step towards learning Machine Learning and data science.

import pandas as pd
import numpy as np
import random

np.random.seed(42)

n = 500

age = np.random.randint(16, 30, size=n)
gender = np.random.choice(["Male", "Female"], size=n)
origin = np.random.choice(["Urban", "Rural"], size=n)

highschool_avg = np.random.normal(75, 10, size=n)
admission_test = np.random.normal(70, 15, size=n)
first_semester_grades = np.random.normal(70, 12, size=n)

socioeconomic_level = np.random.randint(1, 6, size=n)
scholarship = np.random.choice([0, 1], size=n, p=[0.7, 0.3])
loan = np.random.choice([0, 1], size=n, p=[0.8, 0.2])
financial_aid = np.random.choice([0, 1], size=n, p=[0.6, 0.4])

dropout = []
for i in range(n):
    prob = 0.3
    if highschool_avg[i] < 65 or first_semester_grades[i] < 60:
        prob += 0.4
    if socioeconomic_level[i] <= 2:
        prob += 0.2
    dropout.append(np.random.choice([0, 1], p=[1 - prob, prob]))

data = pd.DataFrame({
    "Age": age,
    "Gender": gender,
    "Origin": origin,
    "HighSchool_Avg": highschool_avg,
    "Admission_Test": admission_test,
    "First_Semester_Grades": first_semester_grades,
    "Socioeconomic_Level": socioeconomic_level,
    "Scholarship": scholarship,
    "Loan": loan,
    "Financial_Aid": financial_aid,
    "Dropout": dropout
})

for col in ["HighSchool_Avg", "Admission_Test", "First_Semester_Grades"]:
    data.loc[data.sample(frac=0.05).index, col] = np.nan

outlier_indices = np.random.choice(data.index, size=10, replace=False)
data.loc[outlier_indices, "HighSchool_Avg"] = data["HighSchool_Avg"] * 2

data.to_csv("student_dropout_dataset.csv", index=False)

print("Dataset generado y guardado como student_dropout_dataset.csv")

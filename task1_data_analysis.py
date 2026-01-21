
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student-mat.csv", sep=";")

print("Dataset Shape:", df.shape)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

df = df.drop_duplicates()
print("\nShape after removing duplicates:", df.shape)

average_g3 = df["G3"].mean()
print("\nAverage Final Grade (G3):", average_g3)

students_above_15 = df[df["G3"] > 15].shape[0]
print("Students scoring above 15:", students_above_15)

correlation = df["studytime"].corr(df["G3"])
print("Correlation between study time and G3:", correlation)

gender_average = df.groupby("sex")["G3"].mean()
print("\nAverage Grade by Gender:")
print(gender_average)

plt.figure()
plt.hist(df["G3"], bins=10)
plt.xlabel("Final Grade (G3)")
plt.ylabel("Number of Students")
plt.title("Distribution of Final Grades")
plt.show()

plt.figure()
plt.scatter(df["studytime"], df["G3"])
plt.xlabel("Study Time")
plt.ylabel("Final Grade (G3)")
plt.title("Study Time vs Final Grade")
plt.show()
plt.figure()
gender_average.plot(kind="bar")
plt.xlabel("Gender")
plt.ylabel("Average Final Grade")
plt.title("Average Grade by Gender")
plt.show()

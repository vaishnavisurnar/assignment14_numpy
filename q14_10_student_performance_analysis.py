"""Q10. Mini Project - Student Performance Analysis."""

import numpy as np


np.random.seed(14)

# Generate marks for 10 students and 5 subjects.
marks = np.random.randint(30, 101, size=(10, 5))

print("Student Marks Array (10 students x 5 subjects):")
print(marks)

# Calculate total and average marks for each student.
total_marks = marks.sum(axis=1)
average_marks = marks.mean(axis=1)

print("\nTotal marks of each student:")
print(total_marks)
print("\nAverage marks of each student:")
print(np.round(average_marks, 2))

# Find students with highest and lowest total marks.
highest_student = np.argmax(total_marks)
lowest_student = np.argmin(total_marks)

print("\nStudent with highest total marks:", highest_student + 1)
print("Highest total marks:", total_marks[highest_student])
print("Student with lowest total marks:", lowest_student + 1)
print("Lowest total marks:", total_marks[lowest_student])

# Calculate overall class statistics.
print("\nOverall class mean:", marks.mean())
print("Overall class standard deviation:", marks.std())

# Reshape marks to demonstrate another view of the same data.
reshaped_marks = marks.reshape(5, 10)
print("\nReshaped marks array (5 x 10):")
print(reshaped_marks)

# Extract marks of the top 3 students based on total marks.
top_3_indices = np.argsort(total_marks)[-3:][::-1]
top_3_marks = marks[top_3_indices]

print("\nTop 3 student numbers:", top_3_indices + 1)
print("Marks of top 3 students:")
print(top_3_marks)

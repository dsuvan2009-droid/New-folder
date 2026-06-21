student_grades = {
    "Andy": 67,
    "Bob": 72,
    "Sarah": 99,
    "Henry": 23,
    "Peter": 100
}

average_grade = sum(student_grades.values())/len(student_grades)
print(f"The average grade is: {average_grade}")

max_grade = max(student_grades.values())
print("The student with the highest grade is:", next(name for name, grade in student_grades.items() if grade == max_grade))
min_grade = min(student_grades.values())
print("The student with the lowest grade is:", next(name for name, grade in student_grades.items() if grade == min_grade))

student_name = input("Enter the name of the student to check their grade: ")
if student_name in student_grades:
    print(f"{student_name}'s grade is: {student_grades[student_name]}")
else:
    print(f"{student_name} is not in the student grades list.")
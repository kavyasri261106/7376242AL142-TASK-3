n = int(input("Enter number of students: "))
student_dept = {}
for _ in range(n):
    student = input("Enter student name: ")
    dept = input("Enter department: ")
    student_dept[student] = dept

dept_students = {}
for student, dept in student_dept.items():
    if dept in dept_students:
        dept_students[dept].append(student)
    else:
        dept_students[dept] = [student]

print("Inverted dictionary (dept: [students]):", dept_students)

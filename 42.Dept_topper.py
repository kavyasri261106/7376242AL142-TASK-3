n = int(input("Enter number of students: "))
students = []
for _ in range(n):
    name = input("Enter student name: ")
    dept = input("Enter department: ")
    marks = float(input("Enter marks (out of 100): "))
    students.append({"name": name, "dept": dept, "marks": marks})
dept_topper = {}
for student in students:
    dept = student["dept"]
    if dept not in dept_topper or student["marks"] > dept_topper[dept]["marks"]:
        dept_topper[dept] = {"name": student["name"], "marks": student["marks"]}

print("\nDepartment-wise Topper:")
for dept, topper in dept_topper.items():
    print(f"{dept}: {topper['name']} with marks {topper['marks']:.2f}")

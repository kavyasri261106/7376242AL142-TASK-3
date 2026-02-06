n = int(input("Enter number of students: "))
students = []
for _ in range(n):
    name = input("Enter student name: ")
    marks = float(input("Enter marks (out of 100): "))
    attendance = float(input("Enter attendance (percentage 0-100): "))
    students.append({"name": name, "marks": marks, "attendance": attendance})
performance_index = {student["name"]: 0.7 * student["marks"] + 0.3 * student["attendance"] for student in students}
print("\nPerformance Index of Students:")
for name, index in performance_index.items():
    print(f"{name}: {index:.2f}")

topper = max(performance_index, key=performance_index.get)
print(f"\nTopper: {topper} with index {performance_index[topper]:.2f}")

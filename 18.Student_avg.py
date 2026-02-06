n = int(input())
students = {}
for _ in range(n):
    name = input()
    marks = list(map(int, input().split()))
    students[name] = sum(marks)/len(marks)
print(students)

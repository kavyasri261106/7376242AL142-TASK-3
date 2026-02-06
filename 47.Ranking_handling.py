n = int(input("Enter number of students: "))
students = []
for _ in range(n):
    name = input("Enter name: ")
    score = float(input("Enter score: "))
    students.append((name, score))
students.sort(key=lambda x: x[1], reverse=True)
ranks = []
current_rank = 1
prev_score = None
skip_count = 0
for i, (name, score) in enumerate(students):
    if score == prev_score:
        ranks.append(current_rank)
        skip_count += 1
    else:
        current_rank += skip_count
        ranks.append(current_rank)
        skip_count = 1
        prev_score = score

print("\nStudent Rankings:")
for (name, score), rank in zip(students, ranks):
    print(f"{name}: Score = {score}, Rank = {rank}")

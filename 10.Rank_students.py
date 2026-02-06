names = list(input("Enter names separated by space: ").split())
marks = list(map(int, input("Enter marks separated by space: ").split()))
unique_marks = sorted(set(marks), reverse=True)
rank_map = {}
rank = 1
for m in unique_marks:
    rank_map[m] = rank
    rank += 1
print("\nName and Rank:")
for i in range(len(names)):
    print(names[i], "-> Rank", rank_map[marks[i]])

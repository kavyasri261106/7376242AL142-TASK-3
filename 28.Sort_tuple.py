data = []
n = int(input("Enter number of tuples: "))
for _ in range(n):
    name = input("Enter name: ")
    score = float(input("Enter score: "))
    data.append((name, score))
sorted_data = sorted(data, key=lambda x: x[1], reverse=True)
print("Sorted list by score (descending):")
for item in sorted_data:
    print(item)

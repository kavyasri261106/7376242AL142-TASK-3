tuples_list = []
n = int(input("Enter number of tuples: "))
for _ in range(n):
    t = tuple(input("Enter tuple elements separated by space: ").split())
    tuples_list.append(t)
frequency = {}
for t in tuples_list:
    if t in frequency:
        frequency[t] += 1
    else:
        frequency[t] = 1

print("Tuple Frequencies:", frequency)

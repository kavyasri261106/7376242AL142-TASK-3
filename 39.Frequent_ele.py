from collections import Counter
numbers = list(map(int, input("Enter numbers separated by space: ").split()))
k = int(input("Enter value of K: "))
count = Counter(numbers)
top_k = [num for num, freq in count.most_common(k)]

print(f"Top {k} most frequent elements:", top_k)

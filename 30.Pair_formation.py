numbers = list(map(int, input("Enter numbers separated by space: ").split()))

result = [(num, num**2) for num in numbers]

print("List of tuples (number, square):", result)

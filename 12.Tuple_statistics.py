def tuple_statistics(numbers):
    minimum = min(numbers)
    maximum = max(numbers)
    average = sum(numbers) / len(numbers)
    return (minimum, maximum, average)
n = int(input("Enter number of elements: "))
numbers = []
for i in range(n):
    num = float(input(f"Enter element {i+1}: "))
    numbers.append(num)
result = tuple_statistics(numbers)
print("Minimum:", result[0])
print("Maximum:", result[1])
print("Average:", result[2])

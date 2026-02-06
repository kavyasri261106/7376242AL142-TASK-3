numbers = list(map(int, input("Enter elements: ").split()))

if len(numbers) == 0:
    print("Empty list")
else:
    result = [numbers[0]]

    for i in range(1, len(numbers)):
        if numbers[i] != numbers[i - 1]:
            result.append(numbers[i])

    print("After removing consecutive duplicates:", result)

numbers = list(map(int, input("Enter numbers separated by space: ").split()))
if not numbers:
    print(0)
else:
    max_len = 1
    curr_len = 1

    for i in range(1, len(numbers)):
        if numbers[i] > numbers[i-1]:
            curr_len += 1
            if curr_len > max_len:
                max_len = curr_len
        else:
            curr_len = 1

    print(max_len)

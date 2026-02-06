numbers = list(map(int, input("Enter numbers separated by space: ").split()))
seen = set()
duplicate_found = False
for num in numbers:
    if num in seen:
        duplicate_found = True
        break
    seen.add(num)

if duplicate_found:
    print("The list contains duplicates.")
else:
    print("The list does not contain duplicates.")

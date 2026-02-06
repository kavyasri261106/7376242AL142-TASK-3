n = int(input("Enter number of elements in dictionary: "))
original_dict = {}
for i in range(n):
    key = input("Enter key: ")
    value = input("Enter value: ")
    original_dict[key] = value
reversed_dict = {}

for key, value in original_dict.items():
    reversed_dict[value] = key
print("Original Dictionary:", original_dict)
print("Reversed Dictionary:", reversed_dict)

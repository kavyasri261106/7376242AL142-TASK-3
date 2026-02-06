n = int(input("Enter number of keys in each dictionary: "))
dict1 = {}
dict2 = {}
print("Enter first dictionary:")
for _ in range(n):
    key = input("Enter key: ")
    value = int(input("Enter value: "))
    dict1[key] = value
print("Enter second dictionary:")
for _ in range(n):
    key = input("Enter key: ")
    value = int(input("Enter value: "))
    dict2[key] = value

merged_dict = {key: dict1[key] + dict2[key] for key in dict1}

print("Merged dictionary with summed values:", merged_dict)

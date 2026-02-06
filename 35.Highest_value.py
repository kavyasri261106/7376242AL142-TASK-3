n = int(input("Enter number of key-value pairs: "))
data = {}
for _ in range(n):
    key = input("Enter key: ")
    value = float(input("Enter value: "))
    data[key] = value

highest_key = max(data, key=data.get)

print("Key with the highest value:", highest_key)

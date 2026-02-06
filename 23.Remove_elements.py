data = list(map(int, input("Enter elements of data list: ").split()))
remove_list = list(map(int, input("Enter elements to remove: ").split()))
filtered_data = [item for item in data if item not in remove_list]
print(filtered_data)

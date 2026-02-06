list1 = list(map(int, input("Enter first list elements separated by space: ").split()))
list2 = list(map(int, input("Enter second list elements separated by space: ").split()))

if len(list1) != len(list2):
    print("Lists are of different lengths, cannot be cyclic rotation.")
else:
    doubled_list1 = list1 * 2
    if any(doubled_list1[i:i+len(list2)] == list2 for i in range(len(list1))):
        print("Yes, the second list is a cyclic rotation of the first list.")
    else:
        print("No, the second list is not a cyclic rotation of the first list.")

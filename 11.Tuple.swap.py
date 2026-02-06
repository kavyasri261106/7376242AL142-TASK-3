t = tuple(map(int, input("Enter exactly two elements: ").split()))
if len(t) != 2:
    print("Error: Please enter exactly two elements")
else:
    t = (t[1], t[0])
    print("Swapped tuple:", t)

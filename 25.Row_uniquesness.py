rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
matrix = []
for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)
all_unique = True
for row in matrix:
    if len(row) != len(set(row)):
        all_unique = False
        break
print(all_unique)

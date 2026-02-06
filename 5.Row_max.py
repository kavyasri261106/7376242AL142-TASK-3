r=int(input("Enter row:"))
c=int(input("Enter column:"))
matrix=[]
for i in range(r):
    row=list(map(int,input("Enter row elements:").split()))
    matrix.append(row)
print("\nMatrix:")
for row in matrix:
    print(row)
for i in matrix:
    max_val=i[0]
    for j in i:
        if j>max_val:
            max_val=j
    print(max_val)
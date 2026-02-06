r=int(input("Enter row:"))
c=int(input("Enter column:"))
matrix=[]
for i in range(r):
    row=list(map(int,input("Enter row elements:").split()))
    matrix.append(row)
print("\nMatrix:")
for row in matrix:
    print(row)
col_sum=[0]*c
for j in range(c):
    for i in range(r):
        col_sum[j]+=matrix[i][j]
for i in range(c):
    print("sum of column",col_sum[i])





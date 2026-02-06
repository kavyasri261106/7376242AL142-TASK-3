n = int(input("Enter the size of the square matrix: "))
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)
primary_sum = 0
secondary_sum = 0
for i in range(n):
    primary_sum += matrix[i][i]
    secondary_sum += matrix[i][n - 1 - i]
print(primary_sum, secondary_sum)

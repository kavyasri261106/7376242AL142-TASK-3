numbers=list(map(int,input("Enter list:").split()))
leaders=[]
n=len(numbers)
for i in range(n):
    is_leader=True
    for j in range(i+1,n):
        if numbers[i]<=numbers[j]:
            is_leader=False
            break
    if is_leader:
        leaders.append(numbers[i])
print("Leader elements:",leaders)
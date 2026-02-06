n=list(map(int,input("Enter list:").split()))
k=int(input("Enter sum value:"))
count=0
for i in range(len(n)):
    for j in range(i+1,len(n)):
        if n[i]+n[j]==k:
            count+=1
print("Number of pairs with sum",k,"is:",count)
n=list(map(int,input("Enter list:").split()))
freq=[]
for i in n:
    if n.count(i)==1:
        freq.append(i)
print("Filtered list:",freq)

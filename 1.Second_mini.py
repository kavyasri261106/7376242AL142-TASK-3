n=list(map(int,input("Enter list:").split()))
min1=min2=float('inf')
if len(n)<2:
    print("Second minimum not possible")
for i in n:
    if i<min1:
        min2=min1
        min1=i
    elif i<min2 and i!=min1:
        min2=i
if min2==float('inf'):
    print("Second minimum not possible")
else:
    print("Second minimum is:",min2)

n=list(map(int,input("Enter list:").split()))
k=int(input("Enter k:"))
k=k%len(n)
rotated=n[-k:]+n[:-k]
print("Rotated list:",rotated)

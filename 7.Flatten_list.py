r=int(input("Enter number of rows:"))
nested_list=[]
for i in range(r):
    sub_list=list(map(int,input("Enter elements of sublist:").split()))
    nested_list.append(sub_list)
flat_list=[]
for sublist in nested_list:
    for i in sublist:
        flat_list.append(i)
print("Flattened list:",flat_list)
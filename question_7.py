L1 = eval(input("Enter List 1: "))
L2 = eval(input("Enter List 2: "));set1=set()
for k in L1:   
    if k in L2:
        set1.add(k)
if len(set1) == 0:
    print("No Common Numbers")
else:
    for k in set1:
        print(k, end=" ")

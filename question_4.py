from question_3 import f
x=f();array=[]
x=x[1:4]
x=x[:,1:4]
print('Array Sliced :')
for k in x :
    for i in k:
        print(i,end=" ")
    print()
C1=x[0]
C2=x[:,2]
for k in range(3):
    a=C1[k]*C2[k]
    array+=[a]
print()
print("Dot Product is : ",sum(array))

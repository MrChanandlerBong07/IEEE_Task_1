x=input("Enter Paragraph : ")
x=x.split();n=0
for k in x :
    if k.lower()==k.lower()[::-1]:
        print(k)
        n+=1
if n==0:
    print("0")

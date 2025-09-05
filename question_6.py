print("How Many Courses do you want to enter : ")
ranges=int(input());L=[];D={};dp={};dg={};dh={}
for k in range(ranges):
    campus=input("Enter Campus Name : ")
    course=input("Enter Course Name : ")
    cutoff=int(input("Enter Cutoffs : "))
    L+=tuple(campus,course,cutoff)
print("List Made , Converting to dictionary")
for k in L:
    if k[0]=="Pilani":
        dp[k[1]]=k[2]
    elif k[1]=="Goa":
        dg[k[1]]=k[2]
    else:
        dh[k[1]]=k[2]
D['Pilani']=dp;D['Goa']=dg;D['Hyderabad']=dh
print("Dictionary Conversion Done ",D,sep='\n')

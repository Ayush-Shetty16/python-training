l=[1,-1,1,-1,-1,1,1,1]
p=0
uns=0
for i in l:
    if i==-1:
        if p>0:
            p-=1
        else:
            uns+=1
    else:
        p+=i
        print(uns)
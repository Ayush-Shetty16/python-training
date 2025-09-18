'''l=[12,10,8,6,4,2,1,3,5,5,9,11]
even=[]
odd=[]
for i in l:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
even.sort(reverse=True)
odd.sort()
res=even+odd
print(res)'''
        
l=[3,5,1,2,8,6,4,7]
l.sort()
l1=[]
for i in l:
    if i%2==0:
        l1.insert(0,i)
    else:
        l1.append(i)
print(l1)
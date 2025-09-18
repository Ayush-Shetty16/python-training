'''a=int(input())
for i in range(1,a):
    if a%i==0:
        print("not prime")
    else:
        print("prime")'''

a=int(input())
flag=0
for i in range(1,a):
    if a%i==0:
        flag+=1
if flag==0:
    print("prime")
else:
    print("not prime")

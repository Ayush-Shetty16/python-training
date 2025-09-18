num=int(input("enter number:"))
while num>9:
    sum=0
    while num>0:
        d=num%10
        sum+=d
        num//=10
    num=sum
if num==1:
    print("magic number")
else:
    print("not a magic number")


'''n=int(input("enter number:"))
s=0
i=1

while i<=n//2:
    if n%i==0:
        s+=i
    i+=1

if s==n and n!=0:
    print(n,"is a perfect number")
else:
    print(n,"is not a perfect number")
'''

num=int(input("enter number:"))
sum=0
for i in range(1,num):
    if num%i==0:
        sum=sum+i
if num==sum:
    print("perfect number")
else:
    print("not perfect number")
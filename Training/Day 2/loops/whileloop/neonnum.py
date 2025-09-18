'''n=int(input("enter the num:"))
sq=n*n
sum=0

while sq:
    d=sq%10
    sum+=d
    sq//=10

if sum==n:
    print("neon")
else:
    print("not neon")'''

num=int(input("enter num:"))
sqr=num*num
while sqr>0:
    d1=sqr//10
    d2=sqr%10
sum=d1+d2
if num==sum:
    print("neon")
else:
    print("not neon")


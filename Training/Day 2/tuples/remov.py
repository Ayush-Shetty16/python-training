a=tuple(map(int,input().split()))
i=int(input())
lst=list(a)
for x in range(len(lst)):
    if x==i:
        lst.remove(x)
print(tuple(lst))
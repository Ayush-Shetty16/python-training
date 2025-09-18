s=input("enter string:")
words=s.split()
res=''
for word in words:
    cap=word[0].upper()+word[1:]
    res+=cap
print(res)
s=input("enter in a string:")
vowels="aeiouAEIOU"
count=0
for ch in s:
    if ch.isaplha() and ch not in vowels:
        count+=1
print("number of consonants:",count)
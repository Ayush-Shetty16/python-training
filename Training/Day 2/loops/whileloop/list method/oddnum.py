my_list = [1, 2, 2, 3, 3, 3, 4, 4, 5]

l = []

print("Elements occurring odd number of times:")
for item in my_list:
    if item not in l:
        if my_list.count(item) % 2 != 0:
            print(l)
        l.append(item)

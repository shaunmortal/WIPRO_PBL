s = {10, 20, 30, 40, 50}

item = int(input("Enter item to remove: "))

if item in s:
    s.remove(item)
    print("Updated Set:", s)
else:
    print("Item not found")
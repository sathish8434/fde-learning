fruits = ["apple", "banana", "mango"]
marks = [80, 92, 67]
print(fruits)

print(fruits[0])    # apple  (counting starts at 0)
print(fruits[2])    # mango
print(fruits[-1])   # mango  (-1 means the last item)

fruits[1] = "grape"        # change an item  → ["apple", "grape", "mango"]
fruits.append("orange")    # add to the end
fruits.remove("apple")     # remove by value
print(len(fruits))         # count the items → 3

for f in fruits:
    print("I like", f)

    marks = [80, 92, 67]
print(sum(marks))               # 239
print(max(marks), min(marks))   # 92 67
print(sum(marks) / len(marks))  # average 79.67
marks.sort()                    # sort → [67, 80, 92]
print(marks)
print("mango" in fruits)        # True / False

print(round(sum(marks) / len(marks), 2))   # 79.67
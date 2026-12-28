for i in range(5):
    print("Hello", i)

for letter in "FDE":
    print(letter)


count = 1
while count <= 3:
    print("Count:", count)
    count = count + 1

while True:
    word = input("Type 'exit' to stop: ")
    if word == "exit":
        break
    print("You typed", word)

total = 0
for n in range(1, 6):
    total = total + n
print("Total:", total)   # 15
    

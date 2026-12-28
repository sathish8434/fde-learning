number = int(input("Enter a number: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

secret = 7
while True:
    guess = int(input("Guess the secret number (1-10): "))
    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        print("Congratulations! You guessed the secret number.")
        break


items = []
while True:
    item = input("Item (type done to finish): ")
    if item == "done":
        break
    items.append(item)

for i, item in enumerate(items, 1):
    print(f"{i}. {item}")



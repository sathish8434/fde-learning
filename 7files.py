with open("notes.txt", "w") as f:
    f.write("Line 1\n")
    f.write("Line 2\n")

with open("notes.txt", "r") as f:
    for line in f:
        print(line.strip())   # .strip() removes the \n at the end


import csv

with open("invoices.csv") as f:
    for row in csv.DictReader(f):
        print(row["id"], row["amount"])
        with open("invoicecopy.csv", "a") as f:
            f.write(f"{row['id']},{row['amount']}\n")




try:
    n = int(input("Number: "))
    print(10 / n)
except ValueError:
    print("That is not a number")
except ZeroDivisionError:
    print("Cannot divide by zero")
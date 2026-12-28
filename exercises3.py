secret = 7
while True:
    try:
        guess = int(input("Guess: "))
    except ValueError:
        print("Numbers only")
        continue            # go back to the start of the loop (one word)
    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        print("Correct!")
        break

def big_invoices(invoices, limit):
    result = []
    for inv in invoices:
        if inv["amount"] > limit:
            result.append(inv)
    return result

invoices = []
import csv
with open("invoices.csv") as f:
    for row in csv.DictReader(f):
        row["amount"] = float(row["amount"])   # text to number
        invoices.append(row)

total = 0
for inv in invoices:
    total += inv["amount"]
print(f"Total: {total}")

big = big_invoices(invoices, 1000)
for inv in big:
    print(inv["id"], inv["vendor"], inv["amount"])

with open("report.txt", "w") as out:      # write mode
    out.write(f"Total: {total}\n")
    for inv in big:
        out.write(f"{inv['id']} {inv['vendor']} {inv['amount']}\n")

        
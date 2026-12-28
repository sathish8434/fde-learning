phonebook = {"Ravi": "98765", "Anu": "91234"}
name = input("Name: ")
if name in phonebook:
    print(f"Number: {phonebook[name]}")
else:
    print("Not found")

sentence = input("Sentence: ")
counts = {}
for word in sentence.split():      # .split() breaks the text into a list of words
    counts[word] = counts.get(word, 0) + 1
for word, n in counts.items():
    print(f"{word}: {n}")

    "the cat  and dog".split()
    
# ['the', 'cat', 'and', 'dog']   (the double space is OK)   

"apple,banana,mango".split(",")
# ['apple', 'banana', 'mango']

"2026-12-22".split("-")
# ['2026', '12', '22']

for word in "2026-12-22".split("-"):
    counts[word] = counts.get(word, 0) + 1
for word, n in counts.items():
    print(f"{word}: {n}")


invoices = [
    {"id": "INV001", "vendor": "ABC", "amount": 1200},
    {"id": "INV002", "vendor": "XYZ", "amount": 450},
    {"id": "INV003", "vendor": "ABC", "amount": 3000},
]
total = 0
for inv in invoices:
    total += inv["amount"]
print(f"Total: {total}")

for inv in invoices:
    if inv["amount"] > 1000:
        print(f"{inv['id']}: {inv['vendor']} - {inv['amount']}")
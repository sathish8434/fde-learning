prices = [120, 45, 300, 80, 999]

pricecount =0
total =0
for price in prices:
       
        total += price
        print(f"Running total: {total}")
        if(price > 100):
            pricecount= pricecount +1   
print (f"count of prices greater than 100: {pricecount}")


amounts = [1200, 450, 3000, 780]
big = []
for a in amounts:
    if a > 1000:
        big.append(a)
print(big)     # [1200, 3000]

big = [a for a in amounts if a > 1000]


with_tax = [a * 1.18 for a in amounts]          # every amount + 18%


class Invoice:
    def __init__(self, inv_id, vendor, amount):
        self.inv_id = inv_id
        self.vendor = vendor
        self.amount = amount

    def __str__(self):
        return f"{self.inv_id} | {self.vendor} | {self.amount}"

inv = [
    Invoice("INV001", "ABC", 1200),
    Invoice("INV002", "XYZ", 450),
    Invoice("INV003", "ABC", 3000),
]

print(inv[0])     # INV001 | ABC | 1200

s = "  ABC Supplies Ltd  "
s.strip()              # "ABC Supplies Ltd"        remove spaces at both ends
s.lower()              # "  abc supplies ltd  "
s.upper()              # "  ABC SUPPLIES LTD  "
s.replace("Ltd", "Limited")
s.strip().startswith("ABC")    # True
"Ltd" in s             # True
"INV001".zfill(8)      # "00INV001"   pad with zeros
", ".join(["ABC", "XYZ", "LMN"])   # "ABC, XYZ, LMN"   (the opposite of split)
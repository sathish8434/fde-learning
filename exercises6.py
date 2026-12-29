
amounts = [1200, 450, 3000, 780, 2200, 150]

price = [a for a in amounts if a < 1000]
print(price)     # [450, 780, 150]

price = [a*2 for a in amounts if a < 1000]
print(price)     # [900, 1560, 300]

price = [sum(a*2 for a in amounts if a < 1000)]
print(price)     # [2760]

price = [a * 2 for a in amounts]
print(price)    # [2400, 900, 6000, 1560, 4400, 300]

total = sum(a for a in amounts if a > 1000)
print(total)    # 6400   (1200 + 3000 + 2200)

class InvoiceBook:

    def __init__(self):
        self.invoices = []

    def add(self, invoice):
        self.invoices.append(invoice)

    def total(self):
        total = 0
        for invoice in self.invoices:
            total += invoice.amount
        return total

    def open_invoices(self):
        result = []
        for invoice in self.invoices:
            if invoice.status == "Open":
                result.append(invoice)
        return result               # after the loop (not indented under the for)

raw = ["  abc supplies ", "XYZ TRADERS", " lmn packaging  "]
for r in raw:
    print(r.strip())

clean = [r.strip().title() for r in raw]
print(clean)    # ['Abc Supplies', 'Xyz Traders', 'Lmn Packaging']


class Vendor:
    def __init__(self, vendor_id, name, country):
        self.vendor_id = vendor_id
        self.name = name
        self.country = country

    def describe(self):
        return f"{self.name} ({self.country})"

    def __str__(self):
        return f"{self.vendor_id} | {self.name} | {self.country}"



vendor1 = Vendor("ABC", "ABC Supplies", "India")
print(vendor1.describe())    # ABC Supplies (India)
print(vendor1)            # ABC | ABC Supplies | India

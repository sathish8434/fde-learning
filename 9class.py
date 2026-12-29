class Invoice:
    def __init__(self, inv_id, vendor, amount):
        self.inv_id = inv_id
        self.vendor = vendor
        self.amount = amount

    def is_big(self, limit=1000):
        return self.amount > limit

    def show(self):
        print(f"{self.inv_id} | {self.vendor} | {self.amount}")

inv1 = Invoice("INV001", "ABC", 1200)
inv2 = Invoice("INV002", "XYZ", 450)

inv1.show()               # INV001 | ABC | 1200
print(inv2.is_big())      # False
print(inv1.is_big())      # True
print(inv2.is_big(300))   # True
print(inv1.amount)        # 1200


invoices = [
    Invoice("INV001", "ABC", 1200),
    Invoice("INV002", "XYZ", 450),
    Invoice("INV003", "ABC", 3000),
]
for inv in invoices:
    if inv.is_big():
        inv.show()

class TaxInvoice(Invoice):
    def __init__(self, inv_id, vendor, amount, tax_rate):
        super().__init__(inv_id, vendor, amount)   # call the parent's __init__
        self.tax_rate = tax_rate

    def total(self):
        return self.amount * (1 + self.tax_rate)

t = TaxInvoice("INV009", "LMN", 1000, 0.18)
print(t.total())    # 1180.0
t.show()            # inherited from Invoice

names = [inv.vendor for inv in invoices]        # only the vendor names
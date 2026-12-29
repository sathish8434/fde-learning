class Invoice:
    def __init__(self, inv_id, vendor, amount, status="Open"):
        self.inv_id = inv_id
        self.vendor = vendor
        self.amount = amount
        self.status = status

    def pay(self):
        self.status = "Paid"

    def __str__(self):
        return f"{self.inv_id} | {self.vendor} | {self.amount} | {self.status}"


class InvoiceBook:
    def __init__(self):
        self.invoices = []

    def add(self, invoice):
        self.invoices.append(invoice)

    def total(self):
        return sum(inv.amount for inv in self.invoices)

    def open_invoices(self):
        return [inv for inv in self.invoices if inv.status == "Open"]

class Vendor:
    def __init__(self, vendor_id, name, country):
        self.vendor_id = vendor_id
        self.name = name
        self.country = country

    def describe(self):
        return f"{self.name} ({self.country})"

    def __str__(self):
        return f"{self.vendor_id} | {self.name} | {self.country}"
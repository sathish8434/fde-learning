class invoice:
    def __init__(self, vendor_id,Name,country):
        self.vendor_id = vendor_id
        self.Name = Name
        self.country = country

    def description(self):
        print(f"{self.Name}")


inv1 = invoice("ABC", "ABC Supplies", "India")
inv1.description()


class Invoice:
    def __init__(self, invoice_id, customer, amount, status="Open"):
        self.invoice_id = invoice_id
        self.customer = customer
        self.amount = amount
        self.status = status

    def pay(self):
        self.status = "Paid"

    def __str__(self):
        return f"Invoice {self.invoice_id} | {self.customer} | {self.amount} | {self.status}"


class InvoiceBook:
    def __init__(self):
        self.invoices = []

    def add(self, invoice):
        self.invoices.append(invoice)

    def total(self):
        return sum(invoice.amount for invoice in self.invoices)

    def open_invoices(self):
        return [invoice for invoice in self.invoices if invoice.status == "Open"]


# Test Invoice class
invoice1 = Invoice(101, "ABC Ltd", 1000)

print("Before Payment:", invoice1.status)

invoice1.pay()

print("After Payment:", invoice1.status)


# Test InvoiceBook with 8 invoices
book = InvoiceBook()

book.add(Invoice(101, "ABC Ltd", 1000))
book.add(Invoice(102, "XYZ Ltd", 2000))
book.add(Invoice(103, "DEF Ltd", 1500))
book.add(Invoice(104, "PQR Ltd", 3000))
book.add(Invoice(105, "LMN Ltd", 2500))
book.add(Invoice(106, "JKL Ltd", 1800))
book.add(Invoice(107, "MNO Ltd", 1200))
book.add(Invoice(108, "RST Ltd", 4000))

# Pay some invoices
book.invoices[0].pay()
book.invoices[2].pay()
book.invoices[5].pay()

# Print all invoices
print("\nAll Invoices:")
for invoice in book.invoices:
    print(invoice)

# Calculate total amount
print("\nTotal Invoice Amount:", book.total())

# Get open invoices
print("\nOpen Invoices:")
for invoice in book.open_invoices():
    print(invoice)

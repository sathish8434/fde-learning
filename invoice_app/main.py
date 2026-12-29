from models import Invoice, InvoiceBook, Vendor
from reports import print_report

book = InvoiceBook()
book.add(Invoice("INV001", "ABC", 1200))
book.add(Invoice("INV002", "XYZ", 450))
book.invoices[0].pay()

print("Total:", book.total())
for inv in book.open_invoices():
    print(inv)


v = Vendor("ABC", "ABC Supplies", "India")
print(v.describe())

from models import Invoice, InvoiceBook, Vendor   # import specific names (most common)
import models                             # then use models.Invoice(...)
import models as m                        # short name, like: import pandas as pd

def main():
    print("Running the program")
    print_report(book)

if __name__ == "__main__":
    main()

from models import Invoice, InvoiceBook, Vendor
from reports import print_report


def main():
    book = InvoiceBook()
    book.add(Invoice("INV001", "ABC", 1200))
    book.add(Invoice("INV002", "XYZ", 450))
    book.invoices[0].pay()

    print_report(book)

    v = Vendor("ABC", "ABC Supplies", "India")
    print(v.describe())


if __name__ == "__main__":
    main()
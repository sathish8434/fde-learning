def print_report(book):
    print("Total:", book.total())
    for inv in book.open_invoices():
        print(inv)
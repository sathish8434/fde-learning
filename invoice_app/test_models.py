import pytest
from models import Invoice, InvoiceBook, Vendor

def test_new_invoice_is_open():
    inv = Invoice("INV001", "ABC", 1200)
    assert inv.status == "Open"

def test_pay_changes_status():
    inv = Invoice("INV001", "ABC", 1200)
    inv.pay()
    assert inv.status == "Paid"

def test_book_total():
    book = InvoiceBook()
    book.add(Invoice("INV001", "ABC", 1200))
    book.add(Invoice("INV002", "XYZ", 450))
    assert book.total() == 1650


    
def test_int_of_text_fails():
    pytest.raises(ValueError, int, "abc")

# 1. Open invoices
def test_open_invoices():
    book = InvoiceBook()
    book.add(Invoice("INV001", "ABC", 1200))
    book.add(Invoice("INV002", "XYZ", 450))
    book.add(Invoice("INV003", "LMN", 300))
    book.invoices[0].pay()          # pay the first one
    assert len(book.open_invoices()) == 2


# 2. Vendor describe
def test_vendor_describe():
    v = Vendor("ABC", "ABC Supplies", "India")
    assert v.describe() == "ABC Supplies (India)"


# 3. Empty book
def test_empty_book_total():
    book = InvoiceBook()
    assert book.total() == 0
        
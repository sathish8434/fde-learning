def big_invoices(invoices, limit):
    result = []
    for inv in invoices:
        if inv["amount"] > limit:
            result.append(inv)
    return result

invoices = [
    {"id": "INV001", "vendor": "ABC", "amount": 1200},
    {"id": "INV002", "vendor": "XYZ", "amount": 450},
    {"id": "INV003", "vendor": "ABC", "amount": 3000},
]
print(big_invoices(invoices, 1000))
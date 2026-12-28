import sqlite3

conn = sqlite3.connect("shop.db")     # creates the file shop.db
cur = conn.cursor()

# 1. Count and total per status
print(cur.execute("""
    SELECT status, COUNT(*), SUM(amount)
    FROM invoices
    GROUP BY status
""").fetchall())
# expected: [('Open', 5, 11600.0), ('Paid', 3, 2130.0)]

# 2. Total per country (needs JOIN)
print(cur.execute("""
    SELECT v.country, SUM(i.amount)
    FROM invoices i
    JOIN vendors v ON i.vendor = v.vendor
    GROUP BY v.country
""").fetchall())
# expected: [('India', 6080.0), ('USA', 2650.0)]

# 3. Vendors with no invoices (vendors on the LEFT)
print(cur.execute("""
    SELECT v.vendor
    FROM vendors v
    LEFT JOIN invoices i ON v.vendor = i.vendor
    WHERE i.vendor IS NULL
""").fetchall())
# expected: [('DEF',)]

# 4. Open invoices: total per vendor, biggest first
print(cur.execute("""
    SELECT vendor, SUM(amount)
    FROM invoices
    WHERE status = 'Open'
    GROUP BY vendor
    ORDER BY SUM(amount) DESC
""").fetchall())
# expected: [('PQR', 5000.0), ('ABC', 3950.0), ('XYZ', 2650.0)]

conn.close()


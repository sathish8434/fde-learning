import sqlite3

conn = sqlite3.connect("shop.db")     # creates the file shop.db
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS invoices")
cur.execute("""
CREATE TABLE invoices (
    id      TEXT PRIMARY KEY,
    vendor  TEXT,
    amount  REAL,
    date    TEXT,
    status  TEXT
)
""")

rows = [
    ("INV001", "ABC", 1200, "2026-10-05", "Paid"),
    ("INV002", "XYZ", 450, "2026-10-12", "Open"),
    ("INV003", "ABC", 3000, "2026-11-01", "Open"),
    ("INV004", "LMN", 780, "2026-11-15", "Paid"),
    ("INV005", "XYZ", 2200, "2026-11-20", "Open"),
    ("INV006", "LMN", 150, "2026-12-01", "Paid"),
    ("INV007", "ABC", 950, "2026-12-10", "Open"),
    ("INV008", "PQR", 5000, "2026-12-18", "Open"),
]
cur.executemany("INSERT INTO invoices VALUES (?, ?, ?, ?, ?)", rows)
conn.commit()     # save the changes

for row in cur.execute("SELECT * FROM invoices"):
    print(row)

for row in cur.execute("SELECT id, amount FROM invoices WHERE amount > 1000 ORDER BY amount DESC"):
    print(row)

print(cur.execute("SELECT COUNT(*), SUM(amount) FROM invoices").fetchone())   # (8, 13730.0)

print(cur.execute("select * from invoices where status = 'Open'").fetchall())   # [('INV002', 'XYZ', 450.0, '2026-10-12', 'Open'), ('INV003', 'ABC', 3000.0, '2026-11-01', 'Open'), ('INV005', 'XYZ', 2200.0, '2026-11-20', 'Open'), ('INV007', 'ABC', 950.0, '2026-12-10', 'Open'), ('INV008', 'PQR', 5000.0, '2026-12-18', 'Open')]

for row in cur.execute("SELECT id, amount FROM invoices WHERE vendor = 'ABC' ORDER BY amount DESC"):
    print(row)   # ('INV003', 3000.0), ('INV007', 950.0), ('INV001', 1200.0)

print(cur.execute("select SUM(amount) from invoices where status = 'Open'").fetchone()[0])   # (10650.0,)


print(cur.execute("select id from invoices where date like '2026-11%'").fetchall())  

print(cur.execute("select * from invoices order by amount desc limit 3").fetchall())   # [('INV008', 'PQR', 5000.0, '2026-12-18', 'Open'), ('INV003', 'ABC', 3000.0, '2026-11-01', 'Open'), ('INV005', 'XYZ', 2200.0, '2026-11-20', 'Open')]

count, total = cur.execute("SELECT COUNT(*), SUM(amount) FROM invoices").fetchone()
print(f"{count} invoices, total {total}")   # 8 invoices, total 13730.0

for r in cur.execute("""
    SELECT vendor, COUNT(*), SUM(amount)
    FROM invoices
    GROUP BY vendor
    ORDER BY SUM(amount) DESC
"""):
    print(r)

print(cur.execute("SELECT vendor, SUM(amount) AS total FROM invoices GROUP BY vendor HAVING total > 3000").fetchall())

cur.execute("DROP TABLE IF EXISTS vendors")
cur.execute("CREATE TABLE vendors (vendor TEXT PRIMARY KEY, name TEXT, country TEXT)")
cur.executemany("INSERT INTO vendors VALUES (?, ?, ?)", [
    ("ABC", "ABC Supplies", "India"),
    ("XYZ", "XYZ Traders", "USA"),
    ("LMN", "LMN Packaging", "India"),
    ("DEF", "DEF Logistics", "China"),
])
conn.commit()
print(cur.execute("SELECT i.id, v.name, v.country, i.amount FROM invoices i JOIN vendors v ON i.vendor = v.vendor").fetchall())

print(cur.execute("SELECT i.id, i.vendor, v.name FROM invoices i LEFT JOIN vendors v ON i.vendor = v.vendor WHERE v.vendor IS NULL").fetchall())


conn.close()
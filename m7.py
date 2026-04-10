import sqlite3
import random

conn = sqlite3.connect('lab7.db')
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS users")
cur.execute("DROP TABLE IF EXISTS orders")

cur.execute("""CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)""")
cur.execute("""CREATE TABLE orders (id INTEGER PRIMARY KEY, user_id INTEGER, amount REAL)""")

names = ['Ivan', 'Maria', 'Peter', 'Anna']
for i in range(1, 6):
    cur.execute("INSERT INTO users (name) VALUES (?)", (names[(i-1) % len(names)],))

conn.commit()

cur.execute("SELECT id FROM users")
user_ids = [row[0] for row in cur.fetchall()]

for _ in range(8):
    user_id = random.choice(user_ids)
    amount = round(random.uniform(100, 5000), 2)
    cur.execute("INSERT INTO orders (user_id, amount) VALUES (?, ?)", (user_id, amount))

conn.commit()

print("=== Users table ===")
cur.execute("SELECT * FROM users")
for row in cur.fetchall():
    print(row)

print("\n=== Orders table ===")
cur.execute("SELECT * FROM orders")
for row in cur.fetchall():
    print(row)

conn.close()
import sqlite3
import random
import csv

conn = sqlite3.connect('lab7.db')
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS users")
cur.execute("""CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)""")

names = ['Ivan', 'Maria', 'Peter', 'Anna', 'Sergey']
for _ in range(10):
    cur.execute("INSERT INTO users (name) VALUES (?)", (random.choice(names),))

conn.commit()

cur.execute("SELECT * FROM users")
rows = cur.fetchall()

print("=== Data before export ===")
for row in rows:
    print(row)

with open('export.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['ID', 'Name'])
    writer.writerows(rows)

print("\nData successfully exported to export.csv")

conn.close()
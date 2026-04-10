import sqlite3
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

conn = sqlite3.connect('lab7.db')
cur = conn.cursor()


cur.execute("SELECT * FROM users")
rows = cur.fetchall()

if rows:
    print(f"Найдено записей: {len(rows)}")
    print("-" * 30)
    for row in rows:
        print(f"ID: {row[0]}, Имя: {row[1]}")
else:
    print("Таблица users пуста. Сначала запустите m9.py для генерации данных.")

conn.close()
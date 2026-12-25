import sqlite3

conn = sqlite3.connect("DATA/students.db")
conn.execute("UPDATE users SET role = 'admin' WHERE username = 'Ismail0'")
conn.commit()
conn.close()
print("Done")
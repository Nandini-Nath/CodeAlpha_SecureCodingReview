# insecure_login.py
import sqlite3

# Database setup (insecure: no password hashing)
conn = sqlite3.connect("users.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")

# Insecure: storing plain text password
cursor.execute("INSERT INTO users VALUES ('nandini', 'nath123')")
conn.commit()

def login(username, password):
    # Insecure: SQL Injection risk
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)
    result = cursor.fetchone()
    if result:
        print("✅ Login Successful!")
    else:
        print("❌ Invalid Credentials!")

# Insecure: User input directly passed (no validation)
user = input("Enter username: ")
pwd = input("Enter password: ")
login(user, pwd)

# secure_login.py
import sqlite3
import bcrypt

# Database setup (secure with password hashing)
conn = sqlite3.connect("users.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)")

# ---------- Registration ----------
def register(username, password):
    # Check if username already exists
    cursor.execute("SELECT * FROM users WHERE username=?", (username,))
    if cursor.fetchone():
        print("⚠️ Username already exists. Please choose another.")
        return
    
    # Hash the password securely before storing
    hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    cursor.execute("INSERT INTO users VALUES (?, ?)", (username, hashed_pw))
    conn.commit()
    print("✅ User registered successfully!")

# ---------- Login ----------
def login(username, password):
    cursor.execute("SELECT password FROM users WHERE username=?", (username,))
    result = cursor.fetchone()
    if result and bcrypt.checkpw(password.encode(), result[0]):
        print("✅ Login Successful!")
    else:
        print("❌ Invalid Credentials!")

# ---------- Menu ----------
print("1. Register")
print("2. Login")
choice = input("Enter your choice: ")

if choice == "1":
    user = input("Choose a username: ")
    pwd = input("Choose a password: ")
    register(user, pwd)

elif choice == "2":
    user = input("Enter username: ")
    pwd = input("Enter password: ")
    login(user, pwd)

else:
    print("❌ Invalid choice")

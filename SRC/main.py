import mysql.connector
import hashlib

# Database connection setup
# Note: On Mac, using '127.0.0.1' is often more stable than 'localhost'
try:
    db = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="", 
        database="cyber_vault"
    )
    cursor = db.cursor()
except mysql.connector.Error as err:
    print(f"Error: {err}")
    exit()

def hash_password(password):
    """Securely hash the password using SHA-256 (Cybersecurity best practice)"""
    return hashlib.sha256(password.encode()).hexdigest()

def add_credential():
    site = input("Website/Service name: ")
    user = input("Username: ")
    pwd = input("Password: ")
    
    # Hash the password before storage
    hashed_pwd = hash_password(pwd)
    
    query = "INSERT INTO credentials (site_name, username, encrypted_password) VALUES (%s, %s, %s)"
    cursor.execute(query, (site, user, hashed_pwd))
    db.commit()
    print("✅ Credential stored securely!")

def view_credentials():
    cursor.execute("SELECT site_name, username, encrypted_password FROM credentials")
    results = cursor.fetchall()
    
    print("\n--- Stored Credentials (Hashed) ---")
    for row in results:
        # We only show the first 20 characters of the hash for readability
        print(f"Site: {row[0]} | User: {row[1]} | Hash: {row[2][:20]}...")

# Main Loop
if __name__ == "__main__":
    while True:
        print("\n--- CyberVault Menu ---")
        print("1. Add a new password")
        print("2. View stored accounts")
        print("3. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            add_credential()
        elif choice == "2":
            view_credentials()
        elif choice == "3":
            print("Stay safe!")
            break
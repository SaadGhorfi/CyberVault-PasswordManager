# CyberVault - Secure Password Manager

## 📌 Overview
CyberVault is a Python-based password manager utilizing a **MySQL (XAMPP)** database. This project demonstrates database management (DDL/DML) while implementing core **Cybersecurity** principles.

## 🛡️ Security Features
- **Cryptographic Hashing:** Passwords are never stored in plain text. We implement the **SHA-256** algorithm via the `hashlib` library. This ensures that even if the database is leaked, the actual passwords remain protected.
- **SQL Injection Prevention:** Using parameterized queries with `mysql-connector` to secure database interactions.
- **Data Persistence:** Structured storage on a local MySQL server.

## 🛠️ Setup & Installation

1. **Database Setup:**
   - Start XAMPP and enable the MySQL module.
   - Run the following command in your terminal to initialize the database:
     ```bash
     /Applications/XAMPP/bin/mysql -u root < sql/database_setup.sql
     ```

2. **Dependencies:**
   - Install the required MySQL connector:
     ```bash
     pip install -r requirements.txt
     ```

3. **Running the App:**
   ```bash
   python src/main.py
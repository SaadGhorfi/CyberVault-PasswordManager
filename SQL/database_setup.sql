-- Database creation
CREATE DATABASE IF NOT EXISTS cyber_vault;
USE cyber_vault;

-- Credentials table structure
CREATE TABLE IF NOT EXISTS credentials (
    id INT AUTO_INCREMENT PRIMARY KEY,
    site_name VARCHAR(100) NOT NULL,
    username VARCHAR(100) NOT NULL,
    encrypted_password TEXT NOT NULL
);
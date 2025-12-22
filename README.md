# Bank Management System (Python)

## Project Overview
This is a **console-based Bank Management System** developed using Python.  
The project simulates basic banking operations such as account creation, login authentication, balance inquiry, credit, debit, and account deletion.

The system uses Python dictionaries to store user data and provides a menu-driven interface for user interaction.

---

## Features
- Create a new bank account with a randomly generated account number
- Secure login for existing users using account number and PIN
- Credit money to account
- Debit money with insufficient balance check
- Check account balance
- Delete existing account
- Return to home menu for multiple operations

---

## Technologies Used
- Python
- Built-in `random` module
- Dictionary-based data storage

---

## How the System Works
- User selects whether they are an **existing user** or a **new user**
- New users receive a randomly generated account number and set a PIN
- Existing users log in using account number and PIN
- After login, users can perform banking operations through a menu-driven system
- All user details are stored temporarily during runtime using dictionaries

---

## Limitations
- Data is not stored permanently (no database or file storage)
- PIN is not encrypted
- Suitable for learning and practice purposes only

---

## Note
This project is intended for **educational purposes** to practice Python fundamentals such as functions, conditionals, loops, and data structures.

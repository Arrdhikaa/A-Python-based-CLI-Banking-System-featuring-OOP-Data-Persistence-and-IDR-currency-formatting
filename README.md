# 🏦 Bank Ananta Toer - CLI Banking System (OOP)

A robust Command Line Interface (CLI) banking application built with **Python**. This project implements core software engineering principles to simulate a real-world banking experience, focusing on data security and persistence.

## ✨ Key Features
- **💳 Unique Account Number**: Automatically generates a random 10-digit account number for every new user.
- **🔐 PIN Security**: Sensitive actions (Check Balance, Withdraw, Transfer) are protected by a strict 6-digit PIN verification.
- **💸 Inter-Account Transfer**: Seamlessly transfer funds between users by searching for their unique account number.
- **📜 Automated Ledger**: Real-time transaction logging to individual `.txt` files for both sender and receiver.
- **💾 Data Persistence**: Saves all account data (Name, Balance, PIN, Account Number) into a master database file (`data_bank.txt`) upon exit.
- **🇮🇩 IDR Formatting**: Professional currency display with Indonesian Rupiah (IDR) formatting (e.g., `Rp 1.000.000`).

## 🛠️ Technical Implementation
- **Object-Oriented Programming (OOP)**: Utilizing classes and objects to represent bank accounts and manage their states.
- **Object-to-Object Interaction**: Implementing complex logic where one account object interacts with another during the transfer process.
- **File Handling**: Using Python's file modes (`r`, `w`, `a`) to ensure data is restored (re-instantiated) every time the program starts.
- **Error Handling**: Using `try-except` blocks and input validation to prevent crashes from non-numeric inputs or insufficient balances.

## 🚀 How to Run
1. Make sure you have **Python 3.x** installed.
2. Clone this repository:
   ```bash
   git clone [https://github.com/Arrdhikaa/A-Python-based-CLI-Banking-System-featuring-OOP-Data-Persistence-and-IDR-currency-formatting.git](https://github.com/Arrdhikaa/A-Python-based-CLI-Banking-System-featuring-OOP-Data-Persistence-and-IDR-currency-formatting.git)
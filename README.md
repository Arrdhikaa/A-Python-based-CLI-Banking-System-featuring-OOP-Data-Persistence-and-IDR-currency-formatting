# 🏦 Bank Ananta Toer - Simple Banking System (CLI)

A robust Command Line Interface (CLI) banking application built with Python. This project focuses on implementing **Object-Oriented Programming (OOP)**, **Data Persistence**, and **Input Validation** to simulate a real-world banking experience.

## ✨ Key Features
- **Account Management**: Create and manage multiple user accounts.
- **Persistent Storage**: Data is saved to `.txt` files, ensuring information remains intact even after the program closes.
- **Transaction History**: Automatically generates individual ledger files (`riwayat_*.txt`) for each user to track their financial history.
- **IDR Formatting**: Professional currency display with Indonesian Rupiah (IDR) formatting (e.g., `Rp 1.000.000`).
- **Security Validation**: Prevents negative inputs and ensures sufficient balance before any withdrawal.

## 🛠️ Technical Implementation
- **OOP Concepts**: Utilizing classes and objects to represent bank accounts.
- **File Handling**: Using `try-except` blocks and different file modes (`r`, `w`, `a`) for efficient data management.
- **Data Restoration**: Automatic "Re-instantiation" of objects from saved text data upon startup.

## 🚀 How to Run
1. Make sure you have **Python 3.x** installed.
2. Clone this repository.

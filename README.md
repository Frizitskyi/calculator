# 🧮 Python Calculator

![Python](https://img.shields.io/badge/Python-3.6%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

A clean, interactive **console-based calculator** written in Python. Supports basic arithmetic, power, and modulo operations with input validation and a history feature.

---

## ✨ Features

- ➕ **Addition** — `5 + 3`
- ➖ **Subtraction** — `9 - 4`
- ✖️ **Multiplication** — `6 * 7`
- ➗ **Division** — `10 / 2`
- 🔋 **Power / Exponent** — `2 ** 8`
- 🔢 **Modulo** — `17 % 5`
- 🛡️ **Error handling** — division by zero, invalid input
- 📋 **History** — view last 10 calculations
- 💬 **Inline expressions** — type `5 + 3` directly

---

## 🚀 How to Run

> No external libraries required — uses only the Python standard library.

```bash
# Clone the repository
git clone https://github.com/Frizitskyi/calculator.git
cd calculator

# Run the calculator
python3 calculator.py
```

---

## 🖥️ Example Usage

```
=============================================
         🧮  PYTHON CALCULATOR  🧮
=============================================
  Operations: +  -  *  /  **  %
  Type 'help' for usage, 'quit' to exit
=============================================

  🔢 Enter expression or first number: 2 ** 10

  ✅ Result: 2 ** 10 = 1024

  ----------------------------------------

  🔢 Enter expression or first number: 17 % 5

  ✅ Result: 17 % 5 = 2

  ----------------------------------------

  🔢 Enter expression or first number: history

  📋 Calculation History:
     1. 2 ** 10 = 1024
     2. 17 % 5 = 2

  🔢 Enter expression or first number: quit

  👋 Thanks for using Python Calculator! Goodbye!
```

---

## 📋 Commands

| Command     | Description                        |
|-------------|------------------------------------|
| `help`      | Show available operations and usage |
| `history`   | Display last 10 calculations        |
| `clear`     | Clear calculation history           |
| `quit`      | Exit the calculator                 |

---

## 📁 Project Structure

```
calculator/
├── calculator.py   # Main calculator script
├── README.md       # This file
└── .gitignore      # Python gitignore
```

---

## 🛠️ Requirements

- Python 3.6 or higher

---

## 📜 License

This project is licensed under the **MIT License** — free to use, modify, and distribute.

---

Made with ❤️ by [Frizitskyi](https://github.com/Frizitskyi)

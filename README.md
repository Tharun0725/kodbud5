# Password Strength Checker

A **command‑line** Python application that evaluates password strength based on common security rules and provides helpful feedback.

## Features
- **Menu‑driven interface**: Check a password, view statistics, clear history, or exit.
- **Rule validation** using regular expressions:
  - Minimum length of 8 characters
  - At least one uppercase letter (A‑Z)
  - At least one lowercase letter (a‑z)
  - At least one digit (0‑9)
  - At least one special character (`!@#$%^&*(),.?":{}|<>`)
- **Strength scoring**:
  - 0‑2 rules met → *Very Weak*
  - 3 rules met → *Weak*
  - 4 rules met → *Medium*
  - 5 rules met → *Strong*
- **Detailed feedback** – missing requirements and improvement suggestions.
- **Password length display**.
- **History tracking** (JSON) without storing the raw password.
- **Statistics** – total checks, distribution of strength levels, average length.
- **Clear history** option.
- Robust **exception handling** for user interruptions and I/O errors.

## Prerequisites
- Python 3.8 or newer
- No external packages are required (standard library only).

## Installation
1. Clone or copy the project directory.
2. Ensure the script is executable with Python:
   ```powershell
   python "password_checker.py"
   ```

## Usage
Run the script from a terminal:
```powershell
python "c:/Users/K keerthi reddy/OneDrive/Desktop/thrn5/password_strength_checker/password_checker.py"
```
You will see a menu:
```
=== Password Strength Checker ===
1. Check Password
2. View Statistics
3. Clear History
4. Exit
Select an option (1-4):
```
- **Check Password** – enter a password; the tool will display its length, strength score, missing rules, and suggestions.
- **View Statistics** – shows how many passwords have been evaluated and the distribution of strength levels.
- **Clear History** – deletes the stored `history.json` file.
- **Exit** – quits the program.

## Project Structure
```
password_strength_checker/
├─ password_checker.py   # main application
├─ history.json          # generated automatically (stores only metadata)
└─ README.md             # this file
```

## License
This project is provided under the MIT License – feel free to use, modify, and share.

---
*Happy secure coding!*

# Password Strength Checker CLI
"""Password Strength Checker

Features:
- Menu driven interface
- Checks password against length, uppercase, lowercase, digit, special character
- Provides strength score and missing requirements
- Shows suggestions for improvement
- Maintains a history (JSON) without storing passwords
- Displays statistics (total, strong, weak, etc.)
"""

import re
import json
import os
import sys
from datetime import datetime

# File to store history (JSON list)
HISTORY_FILE = "history.json"

# Regular expression patterns for each rule
PATTERNS = {
    "uppercase": r"[A-Z]",
    "lowercase": r"[a-z]",
    "digit": r"[0-9]",
    "special": r"[!@#$%^&*(),.?\":{}|<>]",
}

def load_history():
    """Load password check history from JSON file.
    Returns a list of records; each record is a dict with keys:
    - timestamp (ISO string)
    - result (str)
    - conditions_met (int)
    - length (int)
    """
    if not os.path.exists(HISTORY_FILE):
        return []
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

def save_history(history):
    """Save the history list to JSON file."""
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(history, f, indent=2)
    except Exception as e:
        print(f"[Error] Unable to save history: {e}")

def check_rules(password):
    """Return a dict indicating which rules are satisfied."""
    results = {
        "length": len(password) >= 8,
    }
    for name, pattern in PATTERNS.items():
        results[name] = bool(re.search(pattern, password))
    return results

def evaluate_strength(results):
    """Return strength description and count of satisfied conditions.
    Excludes length from the count for scoring (as per spec, there are 5 conditions).
    """
    # conditions are uppercase, lowercase, digit, special, length
    condition_names = ["length", "uppercase", "lowercase", "digit", "special"]
    met = sum(1 for name in condition_names if results.get(name))
    # Determine strength label based on met count
    if met <= 2:
        label = "Very Weak"
    elif met == 3:
        label = "Weak"
    elif met == 4:
        label = "Medium"
    else:
        label = "Strong"
    return label, met

def missing_requirements(results):
    """Return a list of human‑readable missing requirement strings."""
    missing = []
    if not results.get("length"):
        missing.append("Minimum length of 8 characters")
    if not results.get("uppercase"):
        missing.append("At least one uppercase letter (A‑Z)")
    if not results.get("lowercase"):
        missing.append("At least one lowercase letter (a‑z)")
    if not results.get("digit"):
        missing.append("At least one numeric digit (0‑9)")
    if not results.get("special"):
        missing.append("At least one special character (!@#$%^&*(),.?\":{}|<>)")
    return missing

def suggestions(password, results):
    """Generate simple suggestions to improve the password.
    This is heuristic – we suggest adding missing categories.
    """
    sug = []
    if not results.get("length"):
        needed = 8 - len(password)
        if needed > 0:
            sug.append(f"Add {needed} more character{'s' if needed>1 else ''}.")
    if not results.get("uppercase"):
        sug.append("Add an uppercase letter.")
    if not results.get("lowercase"):
        sug.append("Add a lowercase letter.")
    if not results.get("digit"):
        sug.append("Add a digit.")
    if not results.get("special"):
        sug.append("Add a special character.")
    return sug

def record_history(result_label, met, length):
    history = load_history()
    entry = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "result": result_label,
        "conditions_met": met,
        "length": length,
    }
    history.append(entry)
    save_history(history)

def show_statistics():
    history = load_history()
    total = len(history)
    strong = sum(1 for h in history if h["result"] == "Strong")
    very_weak = sum(1 for h in history if h["result"] == "Very Weak")
    weak = sum(1 for h in history if h["result"] == "Weak")
    medium = sum(1 for h in history if h["result"] == "Medium")
    print("=== Password Check Statistics ===")
    print(f"Total passwords checked : {total}")
    print(f"Very Weak            : {very_weak}")
    print(f"Weak                 : {weak}")
    print(f"Medium               : {medium}")
    print(f"Strong               : {strong}")
    if total > 0:
        print(f"Strong percentage    : {strong/total*100:.1f}%")

def clear_history():
    if os.path.exists(HISTORY_FILE):
        try:
            os.remove(HISTORY_FILE)
            print("History cleared.")
        except Exception as e:
            print(f"[Error] Could not delete history file: {e}")
    else:
        print("No history file found.")

def check_password_flow():
    try:
        password = input("Enter password to evaluate: ")
    except (EOFError, KeyboardInterrupt):
        print("\nInput interrupted. Returning to menu.")
        return
    results = check_rules(password)
    strength_label, met = evaluate_strength(results)
    print("\n--- Result ---")
    print(f"Password length: {len(password)}")
    if met == 5:
        print("Strong Password")
    else:
        print("Weak Password")
    print(f"Strength score : {strength_label} ({met}/5 conditions met)")
    if met < 5:
        missing = missing_requirements(results)
        if missing:
            print("Missing requirements:")
            for req in missing:
                print(f" - {req}")
        sugg = suggestions(password, results)
        if sugg:
            print("Suggestions to improve:")
            for s in sugg:
                print(f" * {s}")
    # Record in history (do not store the password itself)
    record_history(strength_label, met, len(password))

def main_menu():
    while True:
        print("\n=== Password Strength Checker ===")
        print("1. Check Password")
        print("2. View Statistics")
        print("3. Clear History")
        print("4. Exit")
        choice = input("Select an option (1-4): ")
        if choice == "1":
            check_password_flow()
        elif choice == "2":
            show_statistics()
        elif choice == "3":
            confirm = input("Are you sure you want to clear history? (y/N): ").lower()
            if confirm == "y":
                clear_history()
        elif choice == "4":
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid selection. Please choose 1-4.")

if __name__ == "__main__":
    try:
        main_menu()
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

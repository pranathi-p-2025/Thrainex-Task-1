import re
import random
import string
import hashlib

def get_password():
    return input("Enter your password: ")

def check_complexity(password):
    score = 0
    if re.search(r"[A-Z]", password): score += 1
    if re.search(r"[a-z]", password): score += 1
    if re.search(r"[0-9]", password): score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): score += 1
    return score

def evaluate_strength(password):
    if len(password) >= 10 and check_complexity(password) == 4:
        return "Very Strong 💪"
    elif len(password) >= 8 and check_complexity(password) >= 3:
        return "Strong 👍"
    elif len(password) >= 6:
        return "Moderate ⚠️"
    else:
        return "Weak ❌"

def suggest_password():
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(12))

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def save_password(hash_pwd):
    with open("passwords.txt", "a") as file:
        file.write(hash_pwd + "\n")

def is_reused(hash_pwd):
    try:
        with open("passwords.txt", "r") as file:
            return hash_pwd in file.read()
    except FileNotFoundError:
        return False

# Main
pwd = get_password()

print("Strength:", evaluate_strength(pwd))

if evaluate_strength(pwd) in ["Weak ❌", "Moderate ⚠️"]:
    print("Suggested Password:", suggest_password())

hashed = hash_password(pwd)

if is_reused(hashed):
    print("⚠️ Password already used!")
else:
    save_password(hashed)
    print("Password stored securely.")
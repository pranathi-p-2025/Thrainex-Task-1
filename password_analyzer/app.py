from flask import Flask, request, render_template_string
import re
import random
import string
import hashlib
import os

app = Flask(__name__)

# -------- Password Strength Logic --------
def check_complexity(password):
    score = 0
    if re.search(r"[A-Z]", password): score += 1
    if re.search(r"[a-z]", password): score += 1
    if re.search(r"[0-9]", password): score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): score += 1
    return score

def evaluate_strength(password):
    length = len(password)
    complexity = check_complexity(password)

    if length >= 10 and complexity == 4:
        return "Very Strong 💪"
    elif length >= 8 and complexity >= 3:
        return "Strong 👍"
    elif length >= 6:
        return "Moderate ⚠️"
    else:
        return "Weak ❌"

# -------- Password Suggestion --------
def suggest_password():
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(12))

# -------- Uniqueness Check (File DB) --------
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def is_reused(hash_pwd):
    if not os.path.exists("passwords.txt"):
        return False
    with open("passwords.txt", "r") as f:
        return hash_pwd in f.read()

def save_password(hash_pwd):
    with open("passwords.txt", "a") as f:
        f.write(hash_pwd + "\n")

# -------- HTML UI --------
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Password Analyzer</title>
    <style>
        body {
            font-family: Arial;
            background: linear-gradient(to right, #667eea, #764ba2);
            color: white;
            text-align: center;
            padding: 50px;
        }
        .box {
            background: white;
            color: black;
            padding: 30px;
            border-radius: 10px;
            width: 350px;
            margin: auto;
            box-shadow: 0px 0px 20px rgba(0,0,0,0.3);
        }
        input {
            padding: 10px;
            width: 90%;
            margin: 10px;
            border-radius: 5px;
            border: 1px solid #ccc;
        }
        button {
            padding: 10px 20px;
            background: #667eea;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
        button:hover {
            background: #5a67d8;
        }
        .result {
            margin-top: 15px;
            font-weight: bold;
        }
    </style>
</head>
<body>

<div class="box">
    <h2>🔐 Password Strength Analyzer</h2>

    <form method="POST">
        <input type="password" name="password" placeholder="Enter password" required>
        <br>
        <button type="submit">Analyze</button>
    </form>

    {% if strength %}
        <div class="result">Strength: {{ strength }}</div>
        <div>Length: {{ length }}</div>
        <div>Complexity Score: {{ complexity }}/4</div>
        <div>Uniqueness: {{ unique }}</div>

        {% if suggestion %}
            <div style="margin-top:10px;">
                Suggested Strong Password:<br>
                <b>{{ suggestion }}</b>
            </div>
        {% endif %}
    {% endif %}
</div>

</body>
</html>
"""

# -------- Flask Route --------
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        pwd = request.form["password"]

        strength = evaluate_strength(pwd)
        length = len(pwd)
        complexity = check_complexity(pwd)

        hashed = hash_password(pwd)

        if is_reused(hashed):
            unique = "❌ Already Used"
        else:
            unique = "✅ Unique"
            save_password(hashed)

        suggestion = None
        if strength in ["Weak ❌", "Moderate ⚠️"]:
            suggestion = suggest_password()

        return render_template_string(
            HTML,
            strength=strength,
            length=length,
            complexity=complexity,
            unique=unique,
            suggestion=suggestion
        )

    return render_template_string(HTML)

# -------- Run App --------
if __name__ == "__main__":
    app.run(debug=True)
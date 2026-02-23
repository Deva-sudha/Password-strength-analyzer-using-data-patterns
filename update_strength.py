import pandas as pd
import re
import matplotlib.pyplot as plt

# ===============================
# 1️⃣ Load Dataset
# ===============================
data = pd.read_csv("password_dataset.csv")

print("✅ Dataset Loaded Successfully\n")
print(data.head())

passwords = data["password"]

# ===============================
# 2️⃣ Strength Checking Function
# ===============================
def check_strength(password):
    length = len(password)

    has_lower = re.search("[a-z]", password)
    has_upper = re.search("[A-Z]", password)
    has_digit = re.search("[0-9]", password)
    has_special = re.search("[@#$%^&*!]", password)

    # Repeated characters check (like 111111)
    if len(set(password)) == 1:
        return "Very Weak"

    if length < 6:
        return "Very Weak"

    if password.isdigit():
        return "Very Weak"

    if has_lower and has_upper and has_digit and has_special and length >= 8:
        return "Very Strong"

    if has_lower and has_upper and has_digit:
        return "Strong"

    if has_lower and has_digit:
        return "Medium"

    if password.isalpha():
        return "Weak"

    return "Medium"


# ===============================
# 3️⃣ Apply Strength Check
# ===============================
data["Strength"] = passwords.apply(check_strength)

strength_count = data["Strength"].value_counts()

print("\n🔐 Password Strength Summary:\n")
print(strength_count)

# ===============================
# 4️⃣ Pattern Detection
# ===============================
print("\n🔎 Common Weak Patterns Found:\n")

for pwd in passwords:
    if pwd.isdigit():
        print(f"{pwd} -> Only numbers")

    if "123" in pwd:
        print(f"{pwd} -> Contains '123' pattern")

    if pwd.lower() in ["password", "admin", "qwerty"]:
        print(f"{pwd} -> Common leaked password")

    if len(set(pwd)) == 1:
        print(f"{pwd} -> Repeated characters")


# ===============================
# 5️⃣ Professional Visualization
# ===============================
plt.figure(figsize=(8,6))

strength_count = data["Strength"].value_counts()

colors = ["red", "orange", "gold", "green", "darkgreen"]

bars = plt.bar(strength_count.index, strength_count.values,
               color=colors[:len(strength_count)])

plt.title("Password Strength Distribution", fontsize=14, fontweight='bold')
plt.xlabel("Strength Level")
plt.ylabel("Number of Passwords")

plt.grid(axis='y', linestyle='--', alpha=0.5)

# Add value labels
for i in range(len(bars)):
    plt.text(i, strength_count.values[i] + 0.3,
             strength_count.values[i],
             ha='center', fontweight='bold')

plt.tight_layout()
plt.show()

data = pd.read_csv("password_dataset.csv")
print("Dataset Loaded Successfully")
print(data.head())  

import pandas as pd
import re
import matplotlib.pyplot as plt
from collections import Counter

# Load dataset
data = pd.read_csv("password_dataset.csv")

passwords = data["password"]

# Function to check strength
def check_strength(password):
    length = len(password)

    if length < 6:
        return "Very Weak"

    if password.isdigit():
        return "Very Weak"

    if password.isalpha():
        return "Weak"

    if re.search("[a-z]", password) and re.search("[A-Z]", password) and re.search("[0-9]", password):
        return "Strong"

    return "Medium"

# Apply strength check
data["Strength"] = passwords.apply(check_strength)

# Count frequency
strength_count = data["Strength"].value_counts()

print("\nPassword Strength Summary:\n")
print(strength_count)

# 🔍 Identify weak patterns
print("\nCommon Patterns Found:\n")

for pwd in passwords:
    if pwd.isdigit():
        print(f"{pwd} -> Only numbers")
    if "123" in pwd:
        print(f"{pwd} -> Contains '123'")
    if pwd.lower() in ["password", "admin", "qwerty"]:
        print(f"{pwd} -> Common leaked password")

# 📊 Visualization
plt.figure()
strength_count.plot(kind="bar")
plt.title("Password Strength Distribution")
plt.xlabel("Strength")
plt.ylabel("Count")
plt.show()

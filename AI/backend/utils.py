import hashlib
import json
import os

# 🔐 Hash a password using SHA256
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ✅ Compare raw password with stored hashed password
def verify_password(raw_password, hashed_password):
    return hash_password(raw_password) == hashed_password

# 📁 Load JSON file safely
def load_json_file(filename):
    if not os.path.exists(filename):
        return {}
    with open(filename, 'r') as f:
        return json.load(f)

# 💾 Save JSON file safely
def save_json_file(filename, data):
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

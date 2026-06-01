import os
import json

PASSWORD_FILE = "passwords.json"

def load_passwords(cipher):
    """Loads and decrypts passwords from the JSON file."""
    if not os.path.exists(PASSWORD_FILE):
        return {}
    
    try:
        with open(PASSWORD_FILE, "r") as f:
            encrypted_data = json.load(f)
        
        # Decrypt dictionary contents
        decrypted_data = {}
        for site, account_info in encrypted_data.items():
            decrypted_user = cipher.decrypt(account_info["username"].encode()).decode()
            decrypted_pass = cipher.decrypt(account_info["password"].encode()).decode()
            decrypted_data[site] = {"username": decrypted_user, "password": decrypted_pass}
        return decrypted_data
    except Exception:
        print("[Error] Failed to decrypt data. Key file might be corrupted.")
        return {}

def save_passwords(passwords, cipher):
    """Encrypts and saves passwords to the JSON file."""
    encrypted_data = {}
    for site, account_info in passwords.items():
        enc_user = cipher.encrypt(account_info["username"].encode()).decode()
        enc_pass = cipher.encrypt(account_info["password"].encode()).decode()
        encrypted_data[site] = {"username": enc_user, "password": enc_pass}
        
    with open(PASSWORD_FILE, "w") as f:
        json.dump(encrypted_data, f, indent=4)
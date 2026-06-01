import os
import hashlib
from cryptography.fernet import Fernet

KEY_FILE = "secret.key"
MASTER_HASH_FILE = "master.hash"

def generate_and_save_key():
    """Generates an AES key for encryption and saves it to a file."""
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as key_file:
        key_file.write(key)

def load_key():
    """Loads the encryption key from the current directory."""
    if not os.path.exists(KEY_FILE):
        generate_and_save_key()
    with open(KEY_FILE, "rb") as key_file:
        return key_file.read()

def hash_password(password):
    """Hashes the master password using SHA-256 for secure verification."""
    return hashlib.sha256(password.encode()).hexdigest()

def setup_master_password():
    """Creates a master password if it doesn't exist yet."""
    if not os.path.exists(MASTER_HASH_FILE):
        print("--- First Time Setup ---")
        while True:
            password = input("Create a strong Master Password: ").strip()
            confirm = input("Confirm Master Password: ").strip()
            if password == confirm and password:
                hashed = hash_password(password)
                with open(MASTER_HASH_FILE, "w") as f:
                    f.write(hashed)
                print("Master password set successfully!\n")
                break
            print("Passwords do not match or are empty. Try again.\n")

def authenticate():
    """Authenticates the user against the stored master password hash."""
    setup_master_password()
    with open(MASTER_HASH_FILE, "r") as f:
        stored_hash = f.read().strip()
    
    attempts = 3
    while attempts > 0:
        password = input("Enter Master Password: ").strip()
        if hash_password(password) == stored_hash:
            print("Access Granted!\n")
            return True
        attempts -= 1
        print(f"Incorrect password. {attempts} attempts remaining.\n")
    
    print("Too many incorrect attempts. Exiting.")
    return False
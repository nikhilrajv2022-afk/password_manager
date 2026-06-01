from cryptography.fernet import Fernet
import encryption
import storage

def add_password(passwords, cipher):
    """Adds a new website credentials entry."""
    site = input("Enter website/app name: ").strip().lower()
    username = input("Enter username/email: ").strip()
    password = input("Enter password: ").strip()
    
    if not site or not username or not password:
        print("All fields are required!\n")
        return

    passwords[site] = {"username": username, "password": password}
    storage.save_passwords(passwords, cipher)
    print(f"Successfully saved credentials for {site.capitalize()}!\n")

def search_password(passwords):
    """Searches for a website and displays credentials."""
    site = input("Enter website to search for: ").strip().lower()
    if site in passwords:
        print(f"\n--- Credentials for {site.capitalize()} ---")
        print(f"Username: {passwords[site]['username']}")
        print(f"Password: {passwords[site]['password']}\n")
    else:
        print(f"No credentials found for '{site}'.\n")

def main():
    print("====================================")
    print("🔒 SECURE PASSWORD MANAGER 🔒")
    print("====================================")
    
    # 1. Authenticate user
    if not encryption.authenticate():
        return

    # 2. Setup cipher
    key = encryption.load_key()
    cipher = Fernet(key)
    
    # 3. Load existing passwords
    passwords = storage.load_passwords(cipher)

    # 4. User interface menu loop
    while True:
        print("1. Add New Password")
        print("2. Search/View Password")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_password(passwords, cipher)
        elif choice == "2":
            search_password(passwords)
        elif choice == "3":
            print("Stay safe! Goodbye.")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.\n")

if __name__ == "__main__":
    main()
    
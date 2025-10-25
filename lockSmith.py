import random
import string
import os

# Always save the file in the same folder as this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PASSWORD_FILE = os.path.join(BASE_DIR, "saved_passwords.txt")

def generate_password(length=12):
    """Generates a random password with mixed characters."""
    all_chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(all_chars) for _ in range(length))
    return password

def save_password(label, password):
    """Saves the password with a label to the file."""
    try:
        with open(PASSWORD_FILE, "a") as file:  # append mode
            file.write(f"{label}: {password}\n")
        print(f"\n Password for '{label}' saved successfully!")
        print(f"File saved at: {os.path.abspath(PASSWORD_FILE)}\n")
    except IOError:
        print("Error saving password to file.")

def view_saved_passwords():
    """Displays all saved passwords."""
    try:
        with open(PASSWORD_FILE, "r") as file:
            content = file.read().strip()
            if content:
                print("\n--- Saved Passwords ---")
                print(content)
                print("---------------------------\n")
            else:
                print("\n No passwords saved yet.\n")
    except FileNotFoundError:
        print("\n No password file found. Try saving one first.\n")

def main():
    print("🔐 Welcome to LockSmith – Your Personal Password Manager\n")

    while True:
        print("1. Generate New Password")
        print("2. View Saved Passwords")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == '1':
            try:
                length = int(input("\nEnter desired password length (e.g., 12): "))
                password = generate_password(length)
                print(f"\nYour generated password is: {password}\n")

                label = input("Enter a label for this password (e.g., Gmail, GitHub): ").strip()
                if label:
                    save_password(label, password)
                else:
                    print(" Password not saved (no label entered).")

            except ValueError:
                print("\n Please enter a valid number for length.\n")

        elif choice == '2':
            view_saved_passwords()

        elif choice == '3':
            print("\n Exiting LockSmith. Stay secure!")
            break

        else:
            print("\n Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()

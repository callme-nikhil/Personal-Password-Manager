import base64
import json
import os
import secrets
import string
from getpass import getpass

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vault.json")
SYMBOLS = "!@#$%^&*"


def generate_password(length=16):
    if length < 12:
        raise ValueError("Length kam se kam 12 honi chahiye.")
    groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits, SYMBOLS]
    chars = "".join(groups)
    while True:
        password = "".join(secrets.choice(chars) for _ in range(length))
        if all(any(c in group for c in password) for group in groups):
            return password


def _cipher(master, salt):
    key = Scrypt(salt=salt, length=32, n=2**15, r=8, p=1).derive(master.encode())
    return Fernet(base64.urlsafe_b64encode(key))


def save_vault(entries, master, path=FILE_NAME):
    salt = os.urandom(16)
    token = _cipher(master, salt).encrypt(json.dumps(entries).encode())
    data = {"salt": base64.b64encode(salt).decode(), "data": token.decode()}
    temp = path + ".tmp"
    fd = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as file:
        json.dump(data, file)
    os.replace(temp, path)  # crash hone par purani file safe rehti hai


def load_vault(master, path=FILE_NAME):
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)
    cipher = _cipher(master, base64.b64decode(data["salt"]))
    return json.loads(cipher.decrypt(data["data"].encode()))


def unlock():
    if os.path.exists(FILE_NAME):
        master = getpass("Master password: ")
        try:
            return load_vault(master), master
        except (InvalidToken, ValueError, KeyError):
            raise SystemExit("wrong master password.")

    print("WARNING💀: IF YOU EVER FORGET THE PASSWORD YOU CAN'T ACCESS THE VAULT.")
    master = getpass("Create master password (min 8 characters): ")
    if len(master) < 8 or master != getpass("Confirm master password: "):
        raise SystemExit("Password chhota hai ya match nahi hua.")
    save_vault({}, master)
    return {}, master


def main():
    entries, master = unlock()
    while True:
        print("\n--- Personal Password Manager ---")
        print("1. Save\n2. List websites\n3. Show one password\n4. Update\n5. Delete\n6. Generate\n7. Exit")
        choice = input("Enter your choice: ").strip()

        if choice in {"1", "3", "4", "5"}:
            site = input("Website: ").strip()
            if not site:
                print("Website name empty nahi ho sakta.")
                continue
            if choice == "1" and site in entries:
                print("Already exists. Update option use karein.")
                continue
            if choice != "1" and site not in entries:
                print("Website not found.")
                continue

            if choice == "3":
                print(f"{site}: {entries[site]}")
                continue
            if choice == "5":
                del entries[site]
            else:
                password = getpass("Password (blank = auto-generate): ") or generate_password()
                entries[site] = password
            save_vault(entries, master)
            print("Done.")
        elif choice == "2":
            print("\n".join(sorted(entries, key=str.casefold)) or "No data found.")
        elif choice == "6":
            print("Generated Password:", generate_password())
        elif choice == "7":
            break
        else:
            print("Please choose between 1 and 7.")


if __name__ == "__main__":
    main()

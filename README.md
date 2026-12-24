# Personal Password Manager (CLI)

Local password manager that stores entries encrypted behind a master password.

## Features
- Encrypted vault (`vault.json`) using Fernet, with a key derived by scrypt.
- Passwords generated with Python's `secrets` module (16 characters).
- Hidden password input; listing shows website names only.

## Run
```bash
pip install -r requirements.txt
python password_manager.py
```

## Limitations
This is a learning project and has not been security audited. Do not use it for real accounts.
A forgotten master password cannot be recovered. A password you choose to show stays visible in the terminal.

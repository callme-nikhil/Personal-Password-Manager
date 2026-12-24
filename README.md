# Personal Password Manager

A command-line password manager built with Python. It stores website credentials in an encrypted local vault and includes a password generator.

## Features

- Create a master password to initialize the local vault.
- Save, update, and delete website credentials.
- List saved website names without displaying their passwords.
- Reveal an individual saved password when requested.
- Generate random passwords using Python's `secrets` module.
- Encrypt vault contents with Fernet.
- Derive the encryption key from the master password using Scrypt.

## Tech Stack

- Python
- `cryptography` (Fernet and Scrypt)
- JSON for the encrypted vault file
- Python standard library: `secrets`, `getpass`, `json`, and `os`

## Project Structure

```text
project2_password_manager/
├── password_manager.py
├── requirements.txt
└── README.md
```

The `vault.json` file is created locally when you first run the application. It is not included in this repository.

## Requirements

- Python 3.8 or newer
- pip

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
   ```

2. Open the project directory:

   ```bash
   cd YOUR_REPOSITORY/project2_password_manager
   ```

3. Install the dependency:

   ```bash
   pip install -r requirements.txt
   ```

## Run the Application

```bash
python password_manager.py
```

On first run, the application asks you to create and confirm a master password. On later runs, enter that master password to unlock the vault.

## Menu Options

1. Save a website and password.
2. List saved website names.
3. Show the password for one website.
4. Update an existing website password.
5. Delete a saved website entry.
6. Generate a random password.
7. Exit.

If you leave the password prompt blank while saving or updating an entry, the application generates a password automatically.

## Security Notes and Limitations

- This is an educational project and has **not been security audited**. Do not use it to store credentials for real accounts.
- Choose a strong master password and keep it safe. A forgotten master password cannot be recovered.
- A password explicitly displayed by the application remains visible in the terminal.
- Keep `vault.json` private. Do not commit your personal vault file to GitHub.
- The project uses local file storage; it does not provide cloud sync or account recovery.


# Cryptographic Encryption Vault

## Overview

Cryptographic Encryption Vault is a Python-based security tool that encrypts and decrypts all files inside a directory using the Fernet symmetric encryption algorithm from the cryptography library. It recursively scans folders, protects data, and restores files without corruption.

## Features

- Encrypt entire directories
- Decrypt encrypted files
- Recursive folder scanning
- Secure key generation
- Key backup using vault.key
- Preserves file contents after decryption
- Simple command-line interface

## Technologies Used

- Python 3
- Cryptography (Fernet)
- OS Module

## Installation

```bash
pip install cryptography
```

## Run

```bash
python vault.py
```

Choose:

```
e
```

to encrypt or

```
d
```

to decrypt.

## Project Structure

```
cryptographic_encryption_vault/
├── vault.py
├── crypto_utils.py
├── key_manager.py
├── vault.key
├── requirements.txt
├── README.md
└── test_folder/
```

## Future Improvements

- AES-GCM encryption with password-derived keys
- Password-based authentication
- File integrity verification
- GUI interface
- Secure key storage
- Logging and audit trail

## Author

Kalyan Yadav
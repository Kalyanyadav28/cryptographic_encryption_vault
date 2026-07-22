import os
from key_manager import generate_key, load_key
from crypto_utils import encrypt_file, decrypt_file

folder = "test_folder"

if not os.path.exists("vault.key"):
    generate_key()

key = load_key()

choice = input("Encrypt or Decrypt (e/d): ").lower()

for root, dirs, files in os.walk(folder):

    for file in files:

        path = os.path.join(root, file)

        if choice == "e":
            encrypt_file(path, key)
            print("Encrypted:", path)

        elif choice == "d":
            decrypt_file(path, key)
            print("Decrypted:", path)

print("Operation Completed.")
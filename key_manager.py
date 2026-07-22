from cryptography.fernet import Fernet

def generate_key():
    key = Fernet.generate_key()

    with open("vault.key", "wb") as file:
        file.write(key)

    print("Key generated successfully.")

def load_key():
    return open("vault.key", "rb").read()
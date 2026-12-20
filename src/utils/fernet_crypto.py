from cryptography.fernet import Fernet


def generate_key() -> str:
    """
    Generate a new Fernet key.
    :return: The generated key as str.
    """
    return Fernet.generate_key().decode()


def encrypt_message(message: str, key: str) -> str:
    """
    Encrypt a message using the provided Fernet key.
    :param message: The plaintext message to encrypt.
    :param key: The Fernet key for encryption.
    :return: The encrypted message as str.
    """
    key_bytes = key.encode()  # Convert the key string to bytes
    fernet = Fernet(key_bytes)
    return fernet.encrypt(message.encode()).decode()


def decrypt_message_bytes(encrypted_message: str, key: str) -> bytes:
    """
    Decrypt an encrypted message using the provided Fernet key.
    :param encrypted_message: The encrypted message as a string.
    :param key: The Fernet key for decryption.
    :return: The decrypted plaintext message as bytes.
    """
    key_bytes = key.encode()
    fernet = Fernet(key_bytes)
    return fernet.decrypt(encrypted_message.encode())


def decrypt_message(encrypted_message: str, key: str) -> str:
    """
    Decrypt an encrypted message using the provided Fernet key.
    :param encrypted_message: The encrypted message as a string.
    :param key: The Fernet key for decryption.
    :return: The decrypted plaintext message as a string.
    """
    return decrypt_message_bytes(encrypted_message, key).decode()


if __name__ == "__main__":
    # Generate a new key
    key_str = generate_key()
    # print('Generated Key in bytes:', key)
    # key_str = key.decode()
    print('Generated Key in string:', key_str)


    while True:
        message = input("Enter a message to encrypt (or 'q' to exit): ")
        # message = 'Hello, this is a secret message'
        

        if message.lower() in ["q", "quit", "exit", "Q"]:
            print("Goodbye!")
            break

        # Encrypt a message
        plaintext = 'Hello, this is a secret message'
        encrypted_str = encrypt_message(message, key_str)
        # print('Your encrypted message in bytes:', encrypted)
        # encrypted_str = encrypted.decode()
        print('Your encrypted message in string:', encrypted_str)

        message_str = input("Enter your encrypted message to decrypt(or justpress Enter to take the last encrypted message): ").strip()
        if not message_str:
            message_str = encrypted_str

        # Decrypt the message
        decrypted = decrypt_message(message_str, key_str)
        print('Your decrypted message in string:', decrypted)









from utils.fernet_crypto import (
    decrypt_message,
    decrypt_message_bytes,
    encrypt_message,
    generate_key,
)

# from erp_payroll_web_automation_1 import generate_key, encrypt_message, decrypt_message


def test_generate_key():
    my_secret_key = generate_key()
    assert my_secret_key is not None

def test_encrypt_decrypt_message():
    my_secret_message = "Today is the last day for registration."
    my_secret_key = None

    my_secret_key = generate_key()
    assert my_secret_key is not None
    encrypted_str = encrypt_message(my_secret_message, my_secret_key)
    assert encrypted_str is not None
    decrypted = decrypt_message(encrypted_str, my_secret_key)
    assert decrypted == my_secret_message, "Error! Decryption is not working."


def test_decrypt_message_bytes():
    my_secret_message = "Today is the last day for registration."
    my_secret_key = generate_key()

    encrypted_str = encrypt_message(my_secret_message, my_secret_key)
    decrypted = decrypt_message_bytes(encrypted_str, my_secret_key)

    assert decrypted == my_secret_message.encode(), "Error! Byte decryption is not working."



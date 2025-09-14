from cryptography.fernet import Fernet
import os

def get_or_create_key():
    """Get existing key or create a new one and save it"""
    key_file = 'encryption.key'
    if os.path.exists(key_file):
        with open(key_file, 'rb') as f:
            return f.read()
    else:
        key = Fernet.generate_key()
        with open(key_file, 'wb') as f:
            f.write(key)
        return key

KEY = get_or_create_key()
cipher_suite = Fernet(KEY)

def encrypt_image(image_bytes):
    encrypted = cipher_suite.encrypt(image_bytes)
    return encrypted.decode('utf-8')

def decrypt_image(encrypted_string):
    decrypted = cipher_suite.decrypt(encrypted_string.encode('utf-8'))
    return decrypted
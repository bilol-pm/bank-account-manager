import os
import hashlib

def hash_password(password):
    salt = os.urandom(16)
    password_hash = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600000)
    return salt.hex(), password_hash.hex()


def verify_password(password, salt_hex, hash_hex):
    in_byte = bytes.fromhex(salt_hex)
    password_hash = hashlib.pbkdf2_hmac("sha256", password.encode(), in_byte, 600000)
    return password_hash.hex() == hash_hex
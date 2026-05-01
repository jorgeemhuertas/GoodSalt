import os
import hashlib
import binascii
import hmac as hmac_lib

SECRET_KEY = b'clave_simulada_hmac'


def generate_salt(length=16):
    return binascii.hexlify(os.urandom(length)).decode()


def hash_password(password, salt):
    salted_password = salt + password
    return hashlib.sha256(salted_password.encode()).hexdigest()


def generate_hmac(username, password):
    message = f"{username}:{password}"
    return hmac_lib.new(SECRET_KEY, message.encode(), hashlib.sha256).hexdigest()


def verify_hmac(username, password, hmac_received):
    expected_hmac = generate_hmac(username, password)
    return hmac_lib.compare_digest(expected_hmac, hmac_received)

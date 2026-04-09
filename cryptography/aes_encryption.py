import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

# A simple demonstration of AES Encryption
def encrypt_message(plain_text, secret_key):
    # Create a 16-byte key from the secret_key string
    key = hashlib.sha256(secret_key.encode()).digest()[:16]
    cipher = AES.new(key, AES.MODE_ECB)
    
    # Pad the text to match block size and encrypt
    ciphertext = cipher.encrypt(pad(plain_text.encode(), AES.block_size))
    return ciphertext.hex()

message = "Top Secret ISE Project"
password = "my_secure_password"

encrypted = encrypt_message(message, password)
print(f"Original: {message}")
print(f"Encrypted (Hex): {encrypted}")

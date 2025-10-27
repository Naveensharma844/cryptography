from aes_encryption import AESEncryption
from rsa_encryption import RSAEncryption
from utils import save_to_file, read_file

print("🔐 Cryptography Project – Encryption & Decryption Demo 🔐")

print("\n--- AES Encryption ---")
aes = AESEncryption()
msg = "Cybersecurity is power!"
enc = aes.encrypt(msg)
dec = aes.decrypt(enc)

print(f"Original: {msg}")
print(f"Encrypted: {enc}")
print(f"Decrypted: {dec}")

print("\n--- RSA Encryption ---")
rsa = RSAEncryption()
msg2 = "Secure the world with code!"
enc2 = rsa.encrypt(msg2)
dec2 = rsa.decrypt(enc2)

print(f"Original: {msg2}")
print(f"Encrypted: {enc2}")
print(f"Decrypted: {dec2}")

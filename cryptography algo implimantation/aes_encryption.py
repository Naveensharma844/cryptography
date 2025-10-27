from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

class AESEncryption:
    def __init__(self, key=None):
        self.key = key or get_random_bytes(16)  # 128-bit key
        self.cipher = AES.new(self.key, AES.MODE_EAX)

    def encrypt(self, plaintext):
        nonce = self.cipher.nonce
        ciphertext, tag = self.cipher.encrypt_and_digest(plaintext.encode('utf-8'))
        return base64.b64encode(nonce + ciphertext).decode('utf-8')

    def decrypt(self, encrypted_text):
        raw = base64.b64decode(encrypted_text)
        nonce = raw[:16]
        ciphertext = raw[16:]
        cipher = AES.new(self.key, AES.MODE_EAX, nonce=nonce)
        plaintext = cipher.decrypt(ciphertext)
        return plaintext.decode('utf-8')

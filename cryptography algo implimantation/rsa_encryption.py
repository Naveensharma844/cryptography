from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64

class RSAEncryption:
    def __init__(self):
        self.key_pair = RSA.generate(2048)
        self.public_key = self.key_pair.publickey()

    def encrypt(self, message):
        cipher = PKCS1_OAEP.new(self.public_key)
        ciphertext = cipher.encrypt(message.encode('utf-8'))
        return base64.b64encode(ciphertext).decode('utf-8')

    def decrypt(self, encrypted_message):
        cipher = PKCS1_OAEP.new(self.key_pair)
        decrypted = cipher.decrypt(base64.b64decode(encrypted_message))
        return decrypted.decode('utf-8')

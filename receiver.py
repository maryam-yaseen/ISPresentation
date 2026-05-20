from crypto_util import *

with open("message.bin", "rb") as f:
    encrypted_key = f.read(256)
    nonce = f.read(16)
    tag = f.read(16)
    ciphertext = f.read()

aes_key = rsa_decrypt_key(encrypted_key)

message = aes_decrypt(aes_key, nonce, ciphertext, tag)

print("Decrypted Message:")
print(message)
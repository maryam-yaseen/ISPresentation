from crypto_util import *

message = input("Enter Message: ")

aes_key = generate_aes_key()

encrypted_key = rsa_encrypt_key(aes_key)

nonce, ciphertext, tag = aes_encrypt(aes_key, message)

with open("message.bin", "wb") as f:
    f.write(encrypted_key)
    f.write(nonce)
    f.write(tag)
    f.write(ciphertext)

print("Message Encrypted Successfully")
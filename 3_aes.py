from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

secret_key = b'MySecretKey12345'

cipher = AES.new(secret_key, AES.MODE_ECB)

plaintext = input("Enter the plaintext: ")

padded_text = pad(plaintext.encode(), 16)

encrypted_data = cipher.encrypt(padded_text)

print("Encrypted Text (Hex):", encrypted_data.hex())

decrypt_cipher = AES.new(secret_key, AES.MODE_ECB)

decrypted_data = unpad(decrypt_cipher.decrypt(encrypted_data), 16)

print("Decrypted Text:", decrypted_data.decode())
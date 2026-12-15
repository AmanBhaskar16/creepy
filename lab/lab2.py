# Problem 2: Data Encryption Standard (DES)



from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

# DES requires an exact 8-byte (64-bit) key
key_input = input("Enter an 8-character key: ").encode()
if len(key_input) != 8:
    raise ValueError(f"Key must be exactly 8 bytes long (got {len(key_input)} bytes).")

plaintext = input("Enter plaintext: ").encode()

# Initialize DES cipher in ECB mode and pad plaintext to 8-byte blocks
cipher = DES.new(key_input, DES.MODE_ECB)
ciphertext = cipher.encrypt(pad(plaintext, DES.block_size))

# Decrypt and remove padding
decipher = DES.new(key_input, DES.MODE_ECB)
decrypted_text = unpad(decipher.decrypt(ciphertext), DES.block_size)

print("Ciphertext (Hex):", ciphertext.hex())
print("Decrypted Text:", decrypted_text.decode())


# Enter an 8-character key: secret01
# Enter plaintext: Hello World
# Ciphertext (Hex): 4969727319225264f96a69103f445175
# Decrypted Text: Hello World
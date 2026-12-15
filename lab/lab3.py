# Problem 3: Advanced Encryption Standard (AES)

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

# AES requires a 16-byte (AES-128), 24-byte (AES-192), or 32-byte (AES-256) key
key_input = input("Enter a 16-character key: ").encode()
if len(key_input) not in (16, 24, 32):
    raise ValueError(f"AES key must be 16, 24, or 32 bytes long (got {len(key_input)} bytes).")

plaintext = input("Enter plaintext: ").encode()

# Initialize AES cipher in ECB mode and pad plaintext to 16-byte blocks
cipher = AES.new(key_input, AES.MODE_ECB)
ciphertext = cipher.encrypt(pad(plaintext, AES.block_size))

# Decrypt and unpad back to original string
decipher = AES.new(key_input, AES.MODE_ECB)
decrypted_text = unpad(decipher.decrypt(ciphertext), AES.block_size)

print("Ciphertext (Hex):", ciphertext.hex())
print("Decrypted Text:", decrypted_text.decode())


# Enter a 16-character key: MySecretKey12345
# Enter plaintext: Shubham Praveen Prasad
# Ciphertext (Hex): ffd678ec2d712c40c53e8a97c602f4716f2010c3e36e18ff618fef98ab50b8af
# Decrypted Text: Shubham Praveen Prasad
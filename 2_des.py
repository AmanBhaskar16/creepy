# Import DES algorithm from PyCryptodome library
from Crypto.Cipher import DES

# Import padding functions to make plaintext compatible with DES block size
from Crypto.Util.Padding import pad, unpad

# Define an 8-byte secret key (DES requires exactly 8 bytes)
secret_key = b'mykey123'

# Create a DES cipher object using ECB mode
cipher = DES.new(secret_key, DES.MODE_ECB)

# Accept plaintext from the user
plaintext = input("Enter the plaintext: ")

# Apply padding to make the plaintext length a multiple of 8 bytes
padded_text = pad(plaintext.encode(), 8)

# Encrypt the padded plaintext
encrypted_data = cipher.encrypt(padded_text)

# Display the encrypted data in hexadecimal format
print("Encrypted Text (Hex):", encrypted_data.hex())

# Create another DES cipher object with the same secret key and mode
decrypt_cipher = DES.new(secret_key, DES.MODE_ECB)

# Decrypt the encrypted data and remove the added padding
decrypted_data = unpad(decrypt_cipher.decrypt(encrypted_data), 8)

# Convert the decrypted bytes back into a string and display the original plaintext
print("Decrypted Text:", decrypted_data.decode())
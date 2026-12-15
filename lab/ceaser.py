# Caesar Cipher Algorithm

# Function to encrypt the plaintext
def encrypt(text):
    result = ""

    for char in text:
        # Encrypt uppercase letters
        if 'A' <= char <= 'Z':
            result += chr((ord(char) - ord('A') + 3) % 26 + ord('A'))

        # Encrypt lowercase letters
        elif 'a' <= char <= 'z':
            result += chr((ord(char) - ord('a') + 3) % 26 + ord('a'))

        # Keep other characters unchanged
        else:
            result += char

    return result


# Function to decrypt the ciphertext
def decrypt(text):
    result = ""

    for char in text:
        # Decrypt uppercase letters
        if 'A' <= char <= 'Z':
            result += chr((ord(char) - ord('A') - 3) % 26 + ord('A'))

        # Decrypt lowercase letters
        elif 'a' <= char <= 'z':
            result += chr((ord(char) - ord('a') - 3) % 26 + ord('a'))

        # Keep other characters unchanged
        else:
            result += char

    return result


# Take input from the user
plaintext = input("Enter the plaintext: ")

# Perform encryption and decryption
ciphertext = encrypt(plaintext)
decrypted_text = decrypt(ciphertext)

# Display the results
print("Original Message:", plaintext)
print("Encrypted Message:", ciphertext)
print("Decrypted Message:", decrypted_text)


# Enter the plaintext: Hello World
# Original Message: Hello World
# Encrypted Message: Khoor Zruog
# Decrypted Message: Hello World
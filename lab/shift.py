# Problem 1: Caesar Cipher

def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isupper():
            # Shift uppercase characters within ASCII 65-90
            result += chr((ord(char) + shift - 65) % 26 + 65)
        elif char.islower():
            # Shift lowercase characters within ASCII 97-122
            result += chr((ord(char) + shift - 97) % 26 + 97)
        else:
            # Keep spaces and punctuation unchanged
            result += char
    return result

def caesar_decrypt(cipher, shift):
    # Decryption is simply shifting backwards
    return caesar_encrypt(cipher, -shift)

plaintext = input("Enter plaintext: ")
shift = int(input("Enter shift value: "))

encrypted = caesar_encrypt(plaintext, shift)
decrypted = caesar_decrypt(encrypted, shift)

print("Encrypted Text:", encrypted)
print("Decrypted Text:", decrypted)

# Enter plaintext: IIIT Ranchi CNS Lab
# Enter shift value: 3
# Encrypted Text: LLLW Udqfkl FQV Ode
# Decrypted Text: IIIT Ranchi CNS Lab
def caesar_encrypt(message, key):
    encrypted_text = ""

    for character in message:
        if character.isupper():
            # Shift uppercase characters within ASCII 65-90
            encrypted_text += chr((ord(character) + key - 65) % 26 + 65)

        elif character.islower():
            # Shift lowercase characters within ASCII 97-122
            encrypted_text += chr((ord(character) + key - 97) % 26 + 97)

        else:
            # Keep spaces and punctuation unchanged
            encrypted_text += character

    return encrypted_text


def caesar_decrypt(encrypted_message, key):
    # Decryption is simply shifting backwards
    return caesar_encrypt(encrypted_message, -key)


plain_message = input("Enter plaintext: ")
shift_value = int(input("Enter shift value: "))

cipher_text = caesar_encrypt(plain_message, shift_value)
original_text = caesar_decrypt(cipher_text, shift_value)

print("Encrypted Text:", cipher_text)
print("Decrypted Text:", original_text)
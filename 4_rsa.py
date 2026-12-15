p = int(input("Enter first prime number: "))
q = int(input("Enter second prime number: "))

n = p * q
phi = (p - 1) * (q - 1)

e = int(input("Enter public key exponent e: "))

d = pow(e, -1, phi)

print("Public Key:", (e, n))
print("Private Key:", (d, n))

message = int(input("Enter a number (less than {}): ".format(n)))

encrypted_message = pow(message, e, n)
print("Encrypted Message:", encrypted_message)

decrypted_message = pow(encrypted_message, d, n)
print("Decrypted Message:", decrypted_message)
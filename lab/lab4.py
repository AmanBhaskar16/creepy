
# Problem 4: RSA Algorithm

import math

# Choose two prime numbers
p = int(input("Enter prime p: "))
q = int(input("Enter prime q: "))

# Calculate n and phi
n = p * q
phi = (p - 1) * (q - 1)

# Find public key exponent e
e = 2
while e < phi:
    if math.gcd(e, phi) == 1:
        break
    e += 1

# Calculate private key exponent d
d = pow(e, -1, phi)

# Display keys
print(f"Public Key (e, n): ({e}, {n})")
print(f"Private Key (d, n): ({d}, {n})")

# Enter integer message
msg = int(input(f"Enter integer message (< {n}): "))

# Encryption
cipher = pow(msg, e, n)

# Decryption
decrypted = pow(cipher, d, n)

# Display results
print("Encrypted Cipher:", cipher)
print("Decrypted Message:", decrypted)

# Enter prime p: 61
# Enter prime q: 53
# Public Key (e, n): (7, 3233)
# Private Key (d, n): (1783, 3233)
# Enter integer message (< 3233): 65
# Encrypted Cipher: 1317
# Decrypted Message: 65

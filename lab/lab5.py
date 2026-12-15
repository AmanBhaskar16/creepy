#Problem 5: Diffie-Hellman Key Exchange

# Publicly agreed prime (p) and primitive root (g)
p = int(input("Enter prime modulus (p): "))
g = int(input("Enter primitive root (g): "))

# Private keys chosen independently by Alice and Bob
a = int(input("Enter Alice's private key (a): "))
b = int(input("Enter Bob's private key (b): "))

# Compute public keys to exchange over insecure channel
A = pow(g, a, p)
B = pow(g, b, p)

# Compute shared secret independently
secret_alice = pow(B, a, p)
secret_bob = pow(A, b, p)

print("Alice's Public Key:", A)
print("Bob's Public Key:", B)
print("Alice's Shared Secret:", secret_alice)
print("Bob's Shared Secret:", secret_bob)

# Enter prime modulus (p): 23
# Enter primitive root (g): 5
# Enter Alice's private key (a): 6
# Enter Bob's private key (b): 15
# Alice's Public Key: 8
# Bob's Public Key: 19
# Alice's Shared Secret: 2
# Bob's Shared Secret: 2
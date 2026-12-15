prime = int(input("Enter a prime number: "))
generator = int(input("Enter the generator: "))

alice_private = int(input("Enter Alice's private key: "))
bob_private = int(input("Enter Bob's private key: "))

alice_public = pow(generator, alice_private, prime)
bob_public = pow(generator, bob_private, prime)

print("Alice's Public Key:", alice_public)
print("Bob's Public Key:", bob_public)

alice_shared_key = pow(bob_public, alice_private, prime)
bob_shared_key = pow(alice_public, bob_private, prime)

print("Alice's Shared Key:", alice_shared_key)
print("Bob's Shared Key:", bob_shared_key)
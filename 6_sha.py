import hashlib

message = input("Enter the message: ")

hash_value = hashlib.sha1(message.encode('utf-8')).hexdigest()

print("SHA-1 Hash:", hash_value)
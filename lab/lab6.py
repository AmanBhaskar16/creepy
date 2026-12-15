#Problem 6: SHA-1 Hash Digest

import hashlib

text = input("Enter string to hash: ")

# Encode string to bytes and compute SHA-1 digest
sha1_hash = hashlib.sha1(text.encode('utf-8'))

# Output hexadecimal representation
print("SHA-1 Hex Digest:", sha1_hash.hexdigest())


# Enter string to hash: Shubham Praveen Prasad
# SHA-1 Hex Digest: 0c39541b1b587907a6f156015bab8f43957e8805
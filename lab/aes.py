# AES-128 Encryption and Decryption without libraries

# Multiplication in Galois Field GF(2^8)
def multiply(a, b):
    result = 0

    while b:
        if b & 1:
            result ^= a

        a <<= 1

        if a & 0x100:
            a ^= 0x11B

        b >>= 1

    return result


# Generate AES S-box
def generate_sbox():
    sbox = []

    for x in range(256):
        inverse = 0

        if x != 0:
            for y in range(1, 256):
                if multiply(x, y) == 1:
                    inverse = y
                    break

        s = inverse

        for i in range(1, 5):
            s ^= ((inverse << i) | (inverse >> (8 - i))) & 255

        sbox.append(s ^ 0x63)

    return sbox


SBOX = generate_sbox()

# Generate inverse S-box
INV_SBOX = [0] * 256

for i in range(256):
    INV_SBOX[SBOX[i]] = i


# Key Expansion: Generate 11 round keys
def key_expansion(key):
    expanded = list(key)
    rcon = 1

    while len(expanded) < 176:
        temp = expanded[-4:]

        if len(expanded) % 16 == 0:
            temp = temp[1:] + temp[:1]
            temp = [SBOX[x] for x in temp]
            temp[0] ^= rcon
            rcon = multiply(rcon, 2)

        for x in temp:
            expanded.append(expanded[-16] ^ x)

    return [expanded[i:i + 16] for i in range(0, 176, 16)]


# AddRoundKey transformation
def add_round_key(state, key):
    return [a ^ b for a, b in zip(state, key)]


# SubBytes transformation
def sub_bytes(state, inverse=False):
    box = INV_SBOX if inverse else SBOX
    return [box[x] for x in state]


# ShiftRows transformation
def shift_rows(state, inverse=False):
    result = state[:]

    for row in range(4):
        for col in range(4):
            shift = -row if inverse else row

            result[row + 4 * col] = state[
                row + 4 * ((col + shift) % 4)
            ]

    return result


# MixColumns transformation
def mix_columns(state, inverse=False):
    result = []

    matrix = [14, 11, 13, 9] if inverse else [2, 3, 1, 1]

    for col in range(4):
        column = state[4 * col:4 * col + 4]

        for row in range(4):
            value = 0

            for i in range(4):
                value ^= multiply(
                    column[i], matrix[(i - row) % 4]
                )

            result.append(value)

    return result


# Encrypt a 16-byte block
def encrypt(block, keys):

    # Initial AddRoundKey
    state = add_round_key(list(block), keys[0])

    # First 9 encryption rounds
    for r in range(1, 10):
        state = sub_bytes(state)
        state = shift_rows(state)
        state = mix_columns(state)
        state = add_round_key(state, keys[r])

    # Final round without MixColumns
    state = sub_bytes(state)
    state = shift_rows(state)
    state = add_round_key(state, keys[10])

    return bytes(state)


# Decrypt a 16-byte block
def decrypt(block, keys):

    # Initial AddRoundKey
    state = add_round_key(list(block), keys[10])

    # Reverse the encryption rounds
    for r in range(9, 0, -1):
        state = shift_rows(state, True)
        state = sub_bytes(state, True)
        state = add_round_key(state, keys[r])
        state = mix_columns(state, True)

    # Final decryption round
    state = shift_rows(state, True)
    state = sub_bytes(state, True)
    state = add_round_key(state, keys[0])

    return bytes(state)


# Take secret key from the user
key = input("Enter the secret key (16 characters): ").encode()

# Validate secret key length
while len(key) != 16:
    print("Invalid key! Key must be exactly 16 bytes.")
    key = input("Enter the secret key: ").encode()


# Take plaintext from the user
plaintext = input("Enter the plaintext: ")

# Generate round keys
keys = key_expansion(key)

# Convert plaintext into bytes
data = plaintext.encode()

# Add PKCS#7 padding
padding = 16 - len(data) % 16
data += bytes([padding]) * padding

# Encrypt all blocks
ciphertext = b""

for i in range(0, len(data), 16):
    ciphertext += encrypt(data[i:i + 16], keys)

# Decrypt all blocks
decrypted = b""

for i in range(0, len(ciphertext), 16):
    decrypted += decrypt(ciphertext[i:i + 16], keys)

# Remove padding
decrypted = decrypted[:-decrypted[-1]]

# Display results
print("\nOriginal Message:", plaintext)
print("Encrypted Message:", ciphertext.hex())
print("Decrypted Message:", decrypted.decode())
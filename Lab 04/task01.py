import secrets as s
key = s.randbelow(256)  # Generate a random key for encryption/decryption


def encrypt(plaintext, key):
    ciphertext = ""

    for i in range(len(plaintext)):
        ciphertext += chr(ord(plaintext[i]) ^ ord(key[i % len(key)]))

    return ciphertext


def decrypt(ciphertext, key):
    plaintext = ""

    for i in range(len(ciphertext)):
        plaintext += chr(ord(ciphertext[i]) ^ ord(key[i % len(key)]))

    return plaintext


# Take plaintext from user
plaintext = input("Enter plaintext: ")

# Encryption
ciphertext = encrypt(plaintext, key)

print("Encrypted (hex):", ciphertext.encode().hex())

# Decryption
decrypted_text = decrypt(ciphertext, key)

print("Decrypted:", decrypted_text)
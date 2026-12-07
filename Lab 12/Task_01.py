
import random

# Find GCD
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


# Find multiplicative inverse
def multiplicative_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d



# Check prime number
def is_prime(num):
    if num < 2:
        return False

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False

    return True


# Generate public and private keys
def generate_keypair(p, q):
    if not (is_prime(p) and is_prime(q)):
        raise ValueError("Both numbers must be prime.")

    if p == q:
        raise ValueError("Prime numbers must be different.")

    n = p * q
    phi = (p - 1) * (q - 1)

    e = random.randrange(2, phi)

    while gcd(e, phi) != 1:
        e = random.randrange(2, phi)

    d = multiplicative_inverse(e, phi)

    return (e, n), (d, n)


# Encrypt message using public key
def encrypt(public_key, plaintext):
    e, n = public_key

    if any(ord(char) >= n for char in plaintext):
        raise ValueError("Character value must be smaller than n.")

    cipher = [pow(ord(char), e, n) for char in plaintext]

    return cipher


# Decrypt message using private key
def decrypt(private_key, ciphertext):
    d, n = private_key

    plaintext = [chr(pow(char, d, n)) for char in ciphertext]

    return ''.join(plaintext)


# Main program
if __name__ == "__main__":

    print("RSA Encryption and Decryption")

    while True:
        try:
            p = int(input("Enter a prime number: "))
            q = int(input("Enter a second distinct prime number: "))

            if not (is_prime(p) and is_prime(q)):
                print("Invalid input! Both numbers must be prime.")
                continue

            if p == q:
                print("Both prime numbers must be different.")
                continue

            break

        except ValueError:
            print("Please enter valid integers.")

    public, private = generate_keypair(p, q)

    print("\nGenerating RSA Keys...")
    print("Public Key:", public)
    print("Private Key:", private)

    message = input("\nEnter a message to encrypt: ")

    encrypted_msg = encrypt(public, message)

    print("\nEncrypted Message:", encrypted_msg)

    decrypted_msg = decrypt(private, encrypted_msg)

    print("\nDecrypted Message:", decrypted_msg)

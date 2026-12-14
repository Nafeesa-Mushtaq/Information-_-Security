
import random
import hashlib


def check_prime(num):
    if num <= 1:
        return False

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False

    return True


def generate_prime(min_val, max_val):
    while True:
        num = random.randint(min_val, max_val)

        if check_prime(num):
            return num


def modular_inverse(e, phi):
    a, b = e, phi
    x1, x2 = 1, 0

    while b != 0:
        quotient = a // b
        a, b = b, a % b
        x1, x2 = x2, x1 - quotient * x2

    if a != 1:
        raise ValueError("Inverse does not exist")

    return x1 % phi


def sign_message(message, p, q, g, private_key):
    while True:
        k = random.randint(1, q - 1)
        k_inv = modular_inverse(k, q)

        hash_value = int(hashlib.sha256(message.encode()).hexdigest(), 16)

        r = pow(g, k, p) % q

        if r == 0:
            continue

        s = (k_inv * (hash_value + private_key * r)) % q

        if s != 0:
            break

    print("\n----- SIGNING PROCESS -----")
    print("Message:", message)
    print("Hash:", hash_value)
    print("Random k:", k)
    print("Inverse of k:", k_inv)
    print("r:", r)
    print("s:", s)

    return r, s


def verify_signature(message, p, q, g, public_key, r, s):
    print("\n----- VERIFICATION PROCESS -----")

    if not (0 < r < q and 0 < s < q):
        print("Signature is INVALID")
        return

    hash_value = int(hashlib.sha256(message.encode()).hexdigest(), 16)

    w = modular_inverse(s, q)
    u1 = (hash_value * w) % q
    u2 = (r * w) % q

    v = (pow(g, u1, p) * pow(public_key, u2, p) % p) % q

    print("Hash:", hash_value)
    print("w:", w)
    print("u1:", u1)
    print("u2:", u2)
    print("v:", v)
    print("r:", r)

    if v == r:
        print("\nSignature is VALID")
    else:
        print("\nSignature is INVALID")


print("===== DIGITAL SIGNATURE ALGORITHM =====")

q = generate_prime(100, 300)

while True:
    multiplier = random.randint(2, 1000)
    p = multiplier * q + 1

    if check_prime(p):
        break

while True:
    h = random.randint(2, p - 2)
    g = pow(h, (p - 1) // q, p)

    if g > 1:
        break

print("\n----- STEP 1: PUBLIC PARAMETERS -----")
print("p =", p)
print("q =", q)
print("h =", h)
print("g =", g)

private_key = random.randint(1, q - 1)
public_key = pow(g, private_key, p)

print("\n----- STEP 2: USER KEYS -----")
print("Private key x =", private_key)
print("Public key y =", public_key)

message = input("\nEnter original message: ")

r, s = sign_message(message, p, q, g, private_key)

print("\nDigital Signature =", (r, s))

print("\n----- MESSAGE TAMPERING -----")

received_message = input("Enter message again (modify it to test): ")

print("\nOriginal Message:", message)
print("Received Message:", received_message)

verify_signature(received_message, p, q, g, public_key, r, s)

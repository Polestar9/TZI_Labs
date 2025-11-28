import math

def is_prime(n):
    if n <= 1: 
        return False
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0: 
            return False
    return True

def generate_keys(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 3
    while e < phi:
        if math.gcd(e, phi) == 1 and is_prime(e):
            break
        e += 2
    d = pow(e, -1, phi)
    return (e, n), (d, n)

def rsa_encrypt(message, public_key):
    e, n = public_key
    msg_bytes = list(message.encode('utf-8'))
    encrypted = [pow(b, e, n) for b in msg_bytes]
    return encrypted

def rsa_decrypt(cryptogram, private_key):
    d, n = private_key
    decrypted_bytes = [pow(b, d, n) for b in cryptogram]
    decrypted = bytes(decrypted_bytes).decode('utf-8', errors='replace')
    return decrypted

p = 269
q = 271
public, private = generate_keys(p, q)
print("opened key:", public)
print("closed key:", private)
message = "МІН_10"
encrypted = rsa_encrypt(message, public)
print("encrypt:", encrypted)
decrypted = rsa_decrypt(encrypted, private)
print("decrypt:", decrypted)
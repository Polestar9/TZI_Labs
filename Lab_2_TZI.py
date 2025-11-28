alphabet = {
    1: 'А', 2: 'Б', 3: 'В', 4: 'Г', 5: 'Ґ', 6: 'Д', 7: 'Е', 8: 'Є', 9: 'Ж', 10: 'З',
    11: 'И', 12: 'І', 13: 'Ї', 14: 'Й', 15: 'К', 16: 'Л', 17: 'М', 18: 'Н', 19: 'О', 20: 'П',
    21: 'Р', 22: 'С', 23: 'Т', 24: 'У', 25: 'Ф', 26: 'Х', 27: 'Ц', 28: 'Ч', 29: 'Ш', 30: 'Щ',
    31: 'Ь', 32: 'Ю', 33: 'Я', 34: ' ', 35: '0', 36: '1', 37: '2', 38: '3', 39: '4', 40: '5',
    41: '6', 42: '7', 43: '8', 44: '9'
}
code_to_char = alphabet
char_to_code = {v: k for k, v in alphabet.items()}
N = 44

def gamma_encrypt(message, gamma):
    gamma_codes = [char_to_code.get(c, 0) for c in gamma] 
    msg_codes = [char_to_code.get(c, 0) for c in message]
    encrypted_codes = []
    for i in range(len(msg_codes)):
        g = gamma_codes[i % len(gamma_codes)]
        c = (msg_codes[i] + g) % N
        if c == 0: c = N 
        encrypted_codes.append(c)
    encrypted = ''.join(code_to_char.get(code, '?') for code in encrypted_codes)
    return encrypted, encrypted_codes

def gamma_decrypt(cryptogram, gamma):
    gamma_codes = [char_to_code.get(c, 0) for c in gamma]
    crypto_codes = [char_to_code.get(c, 0) for c in cryptogram]
    decrypted_codes = []
    for i in range(len(crypto_codes)):
        g = gamma_codes[i % len(gamma_codes)]
        t = (crypto_codes[i] - g + N) % N
        if t == 0: t = N
        decrypted_codes.append(t)
    decrypted = ''.join(code_to_char.get(code, '?') for code in decrypted_codes)
    return decrypted, decrypted_codes

gamma1 = "БЛАГОВІСТ"
message = "ДИКОПОЛЕВА 65"
encrypted, enc_codes = gamma_encrypt(message, gamma1)
print("Шифрований текст:", encrypted)
print("Коди:", enc_codes)

gamma2 = "ДАРИБОГ"
cryptogram = "УЇТЙЩ5Л ДВНЇБ3ЕАН"
decrypted, dec_codes = gamma_decrypt(cryptogram, gamma2)
print("Дешифрований текст:", decrypted)
print("Коди:", dec_codes)

gamma3 = "ТИГР"
cryptogram = "ХНДИТБ4И3Ї"
decrypted, dec_codes = gamma_decrypt(cryptogram, gamma3)
print("Дешифрований текст:", decrypted)
print("Коди:", dec_codes)

gamma4 = "ТИГР"
message = "ЛЕГІОН 27"
encrypted, enc_codes = gamma_encrypt(message, gamma4)
print("Шифрований текст:", encrypted)
print("Коди:", enc_codes)
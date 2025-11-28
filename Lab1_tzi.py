def ukrainian_order():
    ua_alphabet = [
        "А","Б","В","Г","Ґ","Д","Е","Є","Ж","З","И","І","Ї","Й","К","Л","М","Н","О","П",
        "Р","С","Т","У","Ф","Х","Ц","Ч","Ш","Щ","Ь","Ю","Я"
    ]
    return ua_alphabet, {ch: i for i, ch in enumerate(ua_alphabet)}

def build_key_order(key, order_map):
    indexed = list(enumerate(key))
    def sort_rule(x):
        ch = x[1]
        return (order_map.get(ch, 10**6), x[0])
    sorted_indexed = sorted(indexed, key=sort_rule)
    return [orig_idx for orig_idx, _ in sorted_indexed]
  
def encrypt_transposition(text, key, order_map):
    key = key.upper()
    text = text.upper()
    col_count = len(key)
    order = build_key_order(key, order_map)
    rows = (len(text) + col_count - 1) // col_count
    table = [[' ' for _ in range(col_count)] for _ in range(rows)]
    idx = 0
    for r in range(rows):
        for c in range(col_count):
            if idx < len(text):
                table[r][c] = text[idx]
                idx += 1
    ciphertext = ""
    for col in order:
        for r in range(rows):
            ciphertext += table[r][col]
    return ciphertext

def to_hex_utf8(s):
    return " ".join(f"{b:02X}" for b in s.encode('utf-8'))

ua_alphabet, order_map = ukrainian_order()
while True:
    while True:
        key = input("Enter a key (ONLY CAPITAL UKRAINIAN LETTERS): ").strip()
        if not key:
            print("ERROR: Empty Key, try again.")
            continue
        if any(ch not in ua_alphabet for ch in key):
            print("The key has non-Ukrainian or small letters")
            print("Only CAPITAL letters without any spaces allowed")
            continue
        break
    text = "КРИСТАЛІЧНО ЧИСТИЙ ПЕРЕСТАНОВОЧИНИЙ ШИФРОВАНИЙ ТЕКСТ"
    cipher = encrypt_transposition(text, key, order_map)
    print("Ciphered text:")
    print(cipher)
    print("HEX (UTF-8):")
    print(to_hex_utf8(cipher))
from PIL import Image

def message_to_bits(message: str):
    bits = []
    for char in message:
        byte = ord(char)
        for i in range(8):
            bits.append((byte >> (7-i)) & 1)
    return bits

def bits_to_message(bits):
    chars = []
    for b in range(0, len(bits), 8):
        byte = 0
        for i in range(8):
            if b+i < len(bits):
                byte = (byte << 1) | bits[b+i]
        chars.append(chr(byte))
    return ''.join(chars)

def hide_message(container_file, message, output_file):
    img = Image.open(container_file)
    if img.mode != 'RGB':
        img = img.convert('RGB')
    pixels = list(img.getdata())
    message_bits = message_to_bits(message)
    if len(message_bits) > len(pixels) * 3:
        raise ValueError("Msg a bit too big tbh.")
    new_pixels = []
    bit_idx = 0
    for r, g, b in pixels:
        r_new = (r & 0xFE) | (message_bits[bit_idx] if bit_idx < len(message_bits) else 0)
        bit_idx += 1
        g_new = (g & 0xFE) | (message_bits[bit_idx] if bit_idx < len(message_bits) else 0)
        bit_idx += 1
        b_new = (b & 0xFE) | (message_bits[bit_idx] if bit_idx < len(message_bits) else 0)
        bit_idx += 1
        new_pixels.append((r_new, g_new, b_new))
    img_out = Image.new('RGB', img.size)
    img_out.putdata(new_pixels)
    img_out.save(output_file)
    print(f"Message has been hidden in the {output_file}")
    print(f"Amount of hidden characters: {len(message)}")

def extract_message(stego_file, message_length):
    img = Image.open(stego_file)
    pixels = list(img.getdata())
    bits = []
    for r, g, b in pixels:
        for color in (r, g, b):
            bits.append(color & 1)
    bits = bits[:message_length * 8]
    return bits_to_message(bits)

def view_hidden_message():
    stego_file = input("Enter stego BMP to view: ") + ".bmp"
    length = int(input("Enter expected message length: "))
    msg = extract_message(stego_file, length)
    print("\nexracted msg:")
    print(msg)
    print(f"\ncharacter amount: {len(msg)}")

print("1 - add hidden message to BMP")
print("2 - show hidden message from BMP")
choice = input("your choice: ")
if choice == "1":
    container = input("enter bmp container: ") + ".bmp"
    output_file = input("result bmp: ") + ".bmp"
    message = input("msg to hide: ")
    hide_message(container, message, output_file)
elif choice == "2":
    view_hidden_message()
else:
    print("Invalid option.")
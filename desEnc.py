"""
DES (Data Encryption Standard) Implementation
Simplified but functional version
"""

# DES constants
IP = [58, 50, 42, 34, 26, 18, 10, 2,
      60, 52, 44, 36, 28, 20, 12, 4,
      62, 54, 46, 38, 30, 22, 14, 6,
      64, 56, 48, 40, 32, 24, 16, 8,
      57, 49, 41, 33, 25, 17, 9, 1,
      59, 51, 43, 35, 27, 19, 11, 3,
      61, 53, 45, 37, 29, 21, 13, 5,
      63, 55, 47, 39, 31, 23, 15, 7]

FP = [40, 8, 48, 16, 56, 24, 64, 32,
      39, 7, 47, 15, 55, 23, 63, 31,
      38, 6, 46, 14, 54, 22, 62, 30,
      37, 5, 45, 13, 53, 21, 61, 29,
      36, 4, 44, 12, 52, 20, 60, 28,
      35, 3, 43, 11, 51, 19, 59, 27,
      34, 2, 42, 10, 50, 18, 58, 26,
      33, 1, 41, 9, 49, 17, 57, 25]

PC1 = [57, 49, 41, 33, 25, 17, 9,
       1, 58, 50, 42, 34, 26, 18,
       10, 2, 59, 51, 43, 35, 27,
       19, 11, 3, 60, 52, 44, 36,
       63, 55, 47, 39, 31, 23, 15,
       7, 62, 54, 46, 38, 30, 22,
       14, 6, 61, 53, 45, 37, 29,
       21, 13, 5, 28, 20, 12, 4]

PC2 = [14, 17, 11, 24, 1, 5,
       3, 28, 15, 6, 21, 10,
       23, 19, 12, 4, 26, 8,
       16, 7, 27, 20, 13, 2,
       41, 52, 31, 37, 47, 55,
       30, 40, 51, 45, 33, 48,
       44, 49, 39, 56, 34, 53,
       46, 42, 50, 36, 29, 32]

E = [32, 1, 2, 3, 4, 5,
     4, 5, 6, 7, 8, 9,
     8, 9, 10, 11, 12, 13,
     12, 13, 14, 15, 16, 17,
     16, 17, 18, 19, 20, 21,
     20, 21, 22, 23, 24, 25,
     24, 25, 26, 27, 28, 29,
     28, 29, 30, 31, 32, 1]

P = [16, 7, 20, 21,
     29, 12, 28, 17,
     1, 15, 23, 26,
     5, 18, 31, 10,
     2, 8, 24, 14,
     32, 27, 3, 9,
     19, 13, 30, 6,
     22, 11, 4, 25]

SHIFT = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]

SBOX = [
    # S1
    [[14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
     [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
     [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
     [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]],
    
    # S2
    [[15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
     [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
     [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
     [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9]],
    
    # S3
    [[10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
     [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
     [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
     [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]],
    
    # S4
    [[7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
     [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
     [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
     [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14]],
    
    # S5
    [[2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
     [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
     [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
     [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3]],
    
    # S6
    [[12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
     [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
     [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
     [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13]],
    
    # S7
    [[4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
     [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
     [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
     [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12]],
    
    # S8
    [[13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
     [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
     [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
     [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11]]
]

def text_to_bits(text):
    """Convert text to 64-bit binary string"""
    bits = ''
    for char in text:
        bits += format(ord(char), '08b')
    # Pad to 64 bits if needed
    while len(bits) % 64 != 0:
        bits += '0'
    return bits[:64]  # Take only 64 bits

def bits_to_text(bits):
    """Convert binary string to text"""
    text = ''
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        if len(byte) == 8:
            text += chr(int(byte, 2))
    return text.rstrip('\x00')

def hex_to_bits(hex_str):
    """Convert hex string to binary"""
    bits = ''
    for char in hex_str:
        bits += format(int(char, 16), '04b')
    return bits

def bits_to_hex(bits):
    """Convert binary to hex string"""
    hex_str = ''
    for i in range(0, len(bits), 4):
        nibble = bits[i:i+4]
        hex_str += format(int(nibble, 2), '01x')
    return hex_str.upper()

def permute(bits, table):
    """Permute bits according to table"""
    return ''.join(bits[i-1] for i in table)

def left_shift(bits, n):
    """Left circular shift"""
    return bits[n:] + bits[:n]

def xor(a, b):
    """XOR two bit strings"""
    return ''.join('1' if x != y else '0' for x, y in zip(a, b))

def sbox_substitution(bits):
    """Apply S-box substitution"""
    result = ''
    for i in range(8):
        block = bits[i*6:(i+1)*6]
        row = int(block[0] + block[5], 2)
        col = int(block[1:5], 2)
        val = SBOX[i][row][col]
        result += format(val, '04b')
    return result

def generate_keys(key_bits):
    """Generate 16 round keys"""
    # PC1 permutation
    key = permute(key_bits, PC1)
    
    # Split into halves
    left = key[:28]
    right = key[28:]
    
    keys = []
    for i in range(16):
        # Shift
        left = left_shift(left, SHIFT[i])
        right = left_shift(right, SHIFT[i])
        
        # PC2 permutation
        combined = left + right
        round_key = permute(combined, PC2)
        keys.append(round_key)
    
    return keys

def des_round(left, right, round_key):
    """One DES round"""
    # Expand right to 48 bits
    expanded = permute(right, E)
    
    # XOR with round key
    xored = xor(expanded, round_key)
    
    # S-box substitution
    substituted = sbox_substitution(xored)
    
    # Permutation
    permuted = permute(substituted, P)
    
    # XOR with left
    new_right = xor(left, permuted)
    
    return right, new_right

def process_block(block, key_bits, encrypt=True):
    """Process one 64-bit block"""
    # Initial permutation
    block = permute(block, IP)
    
    # Split
    left = block[:32]
    right = block[32:]
    
    # Generate keys
    keys = generate_keys(key_bits)
    
    if not encrypt:
        keys = keys[::-1]  # Reverse for decryption
    
    # 16 rounds
    for i in range(16):
        left, right = des_round(left, right, keys[i])
    
    # Final permutation
    combined = right + left
    result = permute(combined, FP)
    
    return result

def pad_text(text):
    """PKCS#7 padding"""
    pad_len = 8 - (len(text) % 8)
    return text + chr(pad_len) * pad_len

def unpad_text(text):
    """Remove PKCS#7 padding"""
    pad_len = ord(text[-1])
    return text[:-pad_len]

def des_encrypt(plaintext, key):
    """DES encryption"""
    # Pad text
    plaintext = pad_text(plaintext)
    
    # Prepare key (must be 8 chars = 64 bits)
    if len(key) < 8:
        key = key + ' ' * (8 - len(key))
    key = key[:8]
    key_bits = text_to_bits(key)
    
    # Process blocks
    cipher_bits = ''
    for i in range(0, len(plaintext), 8):
        block = plaintext[i:i+8]
        block_bits = text_to_bits(block)
        cipher_block = process_block(block_bits, key_bits, encrypt=True)
        cipher_bits += cipher_block
    
    # Convert to hex
    cipher_hex = bits_to_hex(cipher_bits)
    
    return cipher_hex

def des_decrypt(cipher_hex, key):
    """DES decryption"""
    # Convert hex to bits
    cipher_bits = hex_to_bits(cipher_hex)
    
    # Prepare key
    if len(key) < 8:
        key = key + ' ' * (8 - len(key))
    key = key[:8]
    key_bits = text_to_bits(key)
    
    # Process blocks
    plain_bits = ''
    for i in range(0, len(cipher_bits), 64):
        block = cipher_bits[i:i+64]
        plain_block = process_block(block, key_bits, encrypt=False)
        plain_bits += plain_block
    
    # Convert to text
    plaintext = bits_to_text(plain_bits)
    
    # Remove padding
    plaintext = unpad_text(plaintext)
    
    return plaintext

# Simple test
if __name__ == "__main__":
    # Test the DES implementation
    print("DES Encryption Test")
    print("=" * 40)
    
    plaintext = "HELLO123"
    key = "SECRETKY"
    
    print(f"Plaintext: {plaintext}")
    print(f"Key: {key}")
    print(f"Key length: {len(key)} chars")
    
    encrypted = des_encrypt(plaintext, key)
    print(f"Encrypted (hex): {encrypted}")
    print(f"Encrypted length: {len(encrypted)} chars")
    
    decrypted = des_decrypt(encrypted, key)
    print(f"Decrypted: {decrypted}")
    
    if plaintext == decrypted:
        print("✓ Test passed!")
    else:
        print("✗ Test failed!")
    
    # Another test
    print("\n" + "=" * 40)
    plaintext2 = "DES TEST"
    key2 = "PASSWORD"
    
    print(f"\nPlaintext: {plaintext2}")
    print(f"Key: {key2}")
    
    encrypted2 = des_encrypt(plaintext2, key2)
    print(f"Encrypted: {encrypted2}")
    
    decrypted2 = des_decrypt(encrypted2, key2)
    print(f"Decrypted: {decrypted2}")
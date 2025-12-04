def rail_fence_encrypt(text, rails):
    text = text.replace(" ", "")
    cipher = []
    for i in range(rails):
        cipher.append("")

    row = 0
    direction = 1

    for char in text:
        cipher[row] += char

        if row == rails - 1:
            direction = -1
        elif row == 0:
            direction = 1

        row += direction

    return ''.join(cipher)

def rail_fence_decrypt(ciphertext, rails):
    # Create empty rails
    rail = []
    for i in range(rails):
        rail.append([])
    
    # Create pattern to determine which character goes to which rail
    pattern = []
    row = 0
    direction = 1
    
    for i in range(len(ciphertext)):
        pattern.append(row)
        
        if row == rails - 1:
            direction = -1
        elif row == 0:
            direction = 1
            
        row += direction
    
    # Sort pattern to get the order for filling rails
    sorted_pattern = sorted([(pattern[i], i) for i in range(len(pattern))])
    
    # Fill rails with ciphertext characters
    index = 0
    for row, pos in sorted_pattern:
        rail[row].append(ciphertext[index])
        index += 1
    
    # Read plaintext by following the zigzag pattern
    plaintext = []
    row = 0
    direction = 1
    
    for i in range(len(ciphertext)):
        plaintext.append(rail[row].pop(0))
        
        if row == rails - 1:
            direction = -1
        elif row == 0:
            direction = 1
            
        row += direction
    
    return ''.join(plaintext)

# Your original encryption function
def rail_fence_encrypt(text, rails):
    text = text.replace(" ", "")
    cipher = []
    for i in range(rails):
        cipher.append("")

    row = 0
    direction = 1

    for char in text:
        cipher[row] += char

        if row == rails - 1:
            direction = -1
        elif row == 0:
            direction = 1

        row += direction

    return ''.join(cipher)

# Test
plaintext = "MEET ME AFTER PARTY"
ciphertext = rail_fence_encrypt(plaintext, 3)
print("plaintext: ", plaintext)
print("ciphertext: ", ciphertext)


decrypted = rail_fence_decrypt(ciphertext, 3)
print("decrypted: ", decrypted)

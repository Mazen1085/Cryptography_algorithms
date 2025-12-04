def autokey_encrypt(plaintext, key, alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
    """
    Encrypt plaintext using AutoKey cipher.
    
    Args:
        plaintext (str): Text to encrypt
        key (str): Encryption key
        alphabet (str): Alphabet to use (default: A-Z)
    
    Returns:
        str: Encrypted ciphertext
    """
    # Convert to uppercase and filter only alphabet characters
    alphabet = alphabet.upper()
    plaintext = ''.join([c.upper() for c in plaintext if c.upper() in alphabet])
    key = ''.join([c.upper() for c in key if c.upper() in alphabet])
    
    if not plaintext:
        return ""
    
    # Generate AutoKey: key + plaintext (trimmed to plaintext length)
    autokey = key + plaintext
    autokey = autokey[:len(plaintext)]
    
    # Encrypt each character
    ciphertext = []
    for i in range(len(plaintext)):
        plain_char = plaintext[i]
        key_char = autokey[i]
        
        plain_index = alphabet.index(plain_char)
        key_index = alphabet.index(key_char)
        
        # Encryption formula: (plain_index + key_index) mod alphabet_length
        cipher_index = (plain_index + key_index) % len(alphabet)
        ciphertext.append(alphabet[cipher_index])
    
    return ''.join(ciphertext)


def autokey_decrypt(ciphertext, key, alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
    """
    Decrypt ciphertext using AutoKey cipher.
    
    Args:
        ciphertext (str): Text to decrypt
        key (str): Decryption key (same as encryption key)
        alphabet (str): Alphabet to use (default: A-Z)
    
    Returns:
        str: Decrypted plaintext
    """
    # Convert to uppercase and filter only alphabet characters
    alphabet = alphabet.upper()
    ciphertext = ''.join([c.upper() for c in ciphertext if c.upper() in alphabet])
    key = ''.join([c.upper() for c in key if c.upper() in alphabet])
    
    if not ciphertext:
        return ""
    
    # Decrypt each character
    plaintext = []
    current_key = key
    
    for i in range(len(ciphertext)):
        if i < len(current_key):
            key_char = current_key[i]
        else:
            # Use previously decrypted plaintext as part of the key
            key_char = plaintext[i - len(current_key)]
        
        cipher_char = ciphertext[i]
        
        cipher_index = alphabet.index(cipher_char)
        key_index = alphabet.index(key_char)
        
        # Decryption formula: (cipher_index - key_index) mod alphabet_length
        plain_index = (cipher_index - key_index) % len(alphabet)
        plaintext.append(alphabet[plain_index])
    
    return ''.join(plaintext)

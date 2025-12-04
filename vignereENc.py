def create_key(plaintext, key):
    n_key = list(key)
    if len(plaintext) == len(key):
        return(n_key)
    else:
        for i in range(len(plaintext) - len(key)):
            n_key+=key[i % len(key)]
    return n_key
def cipherText(plaintext, n_key):
    cipher_text = ""
    for i in range(len(plaintext)):
        cipher_text+= chr((ord(plaintext[i]) + ord(n_key[i]))%26+65)
    return cipher_text
plaintext = "WEAREDISCOVERED"
key = "DECEPTIVE"
key = create_key(plaintext, key)
print(cipherText(plaintext,key))


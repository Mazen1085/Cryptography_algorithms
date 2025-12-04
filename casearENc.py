def Enc_caesar(plaintext,k):
    cipertext=""
    #key between (1 - 25)
    if k>25 or k<1:
         print('Key must be in range from 1 to 25')
    else:
        for i in range(len(plaintext)):
            ch = plaintext[i]
            #once he found a space, skip this iteration, ASCII of space=32
            if ch==" ":
                cipertext +=" "    
            else:
                # ASCII of a=97 ,A=65
                cipertext += chr((ord(ch)+k-97) % 26 + 97)
    return cipertext
plaintext="meet my after party"
k=3
print(Enc_caesar(plaintext,k).upper())


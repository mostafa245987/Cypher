import string

def rot13_char(char):
    if char.isalpha():
        shift = 13
        if char.islower():
            return chr(((ord(char) - ord('a') + shift) % 26) + ord('a'))
        else:
            return chr(((ord(char) - ord('A') + shift) % 26) + ord('A'))
    return char

def rot13_encrypt(text):
    return ''.join(rot13_char(c) for c in text)

def rot13_decrypt(text):
    return rot13_encrypt(text)  


if __name__ == '__main__':
    plain_text = "Hello, World!"
    cipher_text = rot13_encrypt(plain_text)
    decrypted_text = rot13_decrypt(cipher_text)
    
    print("Original Text:", plain_text)
    print("Encrypted Text:", cipher_text)
    print("Decrypted Text:", decrypted_text)

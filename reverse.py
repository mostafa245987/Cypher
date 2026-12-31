def encrypt_reverse(message):
    translated = '' 
    i = len(message) - 1
    while i >= 0:
       translated = translated + message[i]
       i = i - 1
    return translated

def decrypt_reverse(message):
    return encrypt_reverse(message)

if __name__ == '__main__':
    message = input("enter your message")
    translated = encrypt_reverse(message)
    print("The cipher text is : "+ translated)
    message2 = decrypt_reverse(translated)
    print("The plain text is : "+ message2)
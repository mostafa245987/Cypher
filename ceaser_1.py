def encrypt_text(plaintext, n):
    ans = ""
    for ch in plaintext:
        if ch.isupper():
            ans += chr((ord(ch) + n - 65) % 26 + 65)
        elif ch.islower():
            ans += chr((ord(ch) + n - 97) % 26 + 97)
        else:
            ans += ch
    return ans

def decrypt_text(ciphertext, n):
    return encrypt_text(ciphertext, -n)


if __name__ == '__main__':
    plaintext = "the quick brown fox"
    n = 3
    print("Plain Text is : " + plaintext)
    print("Shift pattern is : " + str(n))
    print("Cipher Text is : " + encrypt_text(plaintext, n))


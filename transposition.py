"""
Columnar Transposition Cipher Implementation

This module provides functions to encrypt and decrypt text using the columnar transposition cipher.
The cipher rearranges the plaintext by writing it in rows and reading it in columns according to a numeric key.
"""

def encrypt_transposition(plaintext, key):
    """
    Encrypts the plaintext using columnar transposition cipher.

    Args:
        plaintext (str): The text to encrypt.
        key (str): A string of unique digits representing the column order (e.g., "3214").

    Returns:
        str: The encrypted ciphertext.
    """
    keylen = len(key)
    # Validate key characters and ensure they are unique
    if not key.isalnum():
        raise ValueError("Key must contain only letters and numbers.")
    if len(set(key)) != keylen:
        raise ValueError("Key must contain unique characters for transposition.")

    # Create a dictionary where keys are the key characters, values are empty strings for columns
    dect = {k: "" for k in key}
    # Distribute plaintext characters into columns based on the key sequence
    for i, char in enumerate(plaintext):
        dect[key[i % keylen]] += char
    # Read the columns in sorted key order to form the ciphertext
    return "".join(dect[k] for k in sorted(dect.keys()))

def decrypt_transposition(ciphertext, key):
    """
    Decrypts the ciphertext using columnar transposition cipher.

    Args:
        ciphertext (str): The encrypted text to decrypt.
        key (str): A string of unique digits representing the column order used for encryption.

    Returns:
        str: The decrypted plaintext.
    """
    keylen = len(key)
    length = len(ciphertext)
    # Validate key characters and ensure they are unique
    if not key.isalnum():
        raise ValueError("Key must contain only letters and numbers.")
    if len(set(key)) != keylen:
        raise ValueError("Key must contain unique characters for transposition.")

    # Create placeholders for columns based on each key character
    dect = {k: "" for k in key}
    for i in range(length):
        dect[key[i % keylen]] += " "
    
    # Calculate the size of each column
    column_sizes = {k: len(dect[k]) for k in dect}
    sorted_keys = sorted(dect.keys())
    
    # Split the ciphertext into columns based on calculated sizes
    cipher_columns = {}
    start = 0
    for k in sorted_keys:
        cipher_columns[k] = ciphertext[start: start + column_sizes[k]]
        start += column_sizes[k]
        
    # Reconstruct the plaintext by reading in the original order
    decrypted_text = [""] * length
    column_pointers = {k: 0 for k in sorted_keys}
    
    for i in range(length):
        key_char = key[i % keylen]
        decrypted_text[i] = cipher_columns[key_char][column_pointers[key_char]]
        column_pointers[key_char] += 1
        
    return "".join(decrypted_text)

if __name__ == "__main__":
    plaintext = "helloworld"
    key = "3214"
    ciphertext = encrypt_transposition(plaintext, key)
    print("Ciphertext:", ciphertext)
    print("Decrypted text:", decrypt_transposition(ciphertext, key))

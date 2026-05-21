# caesar_cipher.py - Client 05

def encrypt_message(text, shift):
    result = ""
    for char in text:
        # Simplify calculation using modular arithmetic (%)
        if char.isupper():
            result = result + chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result = result + chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            # Keep spaces and punctuation exactly as they are
            result = result + char
    return result

def decrypt_message(text, shift):
    # To decrypt, we just shift backwards by subtracting
    return encrypt_message(text, -shift)

def main():
    print("::: RUNNING :::")
    print("Caesar Cipher Cryptography Program")
    print("::: RUNNING :::")
    
    secret_msg = input("Enter your secret message text: ")
    shift_key = int(input("Enter key shift step integer value: "))
    
    encrypted = encrypt_message(secret_msg, shift_key)
    print("Encrypted text output: " + encrypted)
    
    decrypted = decrypt_message(encrypted, shift_key)
    print("Decrypted text backup verification: " + decrypted)

if __name__ == '__main__':
    main()

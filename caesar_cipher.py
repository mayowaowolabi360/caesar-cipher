def caesar_cipher(text, shift, mode):
    result = ""

    for char in text:
        # Check if character is a letter
        if char.isalpha():
            # Determine base ASCII value (A or a)
            base = ord('A') if char.isupper() else ord('a')

            if mode == "encrypt":
                new_char = chr((ord(char) - base + shift) % 26 + base)
            elif mode == "decrypt":
                new_char = chr((ord(char) - base - shift) % 26 + base)

            result += new_char
        else:
            # Keep non-alphabet characters unchanged
            result += char

    return result


print("=== Caesar Cipher Program ===")
choice = input("Type 'encrypt' to Encrypt or 'decrypt' to Decrypt: ").lower()
message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

# Normalize large shift values
shift = shift % 26

output = caesar_cipher(message, shift, choice)
print("\nResult:",output)
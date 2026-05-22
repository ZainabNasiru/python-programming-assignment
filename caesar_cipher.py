def encrypt(message, shift):
    result = ""

    for char in message:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char

    return result


def decrypt(message, shift):
    return encrypt(message, -shift)


print("\n--- Caesar Cipher ---")
message = input("Enter message: ")
shift = int(input("Enter shift value: "))
s
encrypted = encrypt(message, shift)
print("Encrypted message:", encrypted)

choice = input("Do you want to decrypt it? (yes/no): ").lower()

if choice == "yes":
    print("Decrypted message:", decrypt(encrypted, shift))
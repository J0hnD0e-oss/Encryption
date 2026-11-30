"""
Testing encyrpiton thingy using ceaser
| description taking from website

1. Caesar cipher - shifts every letter along the alphabet by a number.
   Example with shift 3:  A -> D, B -> E, ... Z -> C
2. XOR cipher - combines each character with a character from a secret
   key. Running the same operation a second time undoes it.


"""



# Caesar cipher

def caesar(text, shift):
    """Shift each letter by `shift` places. Use a negative shift to decrypt."""
    result = ""
    for char in text:
        if char.isalpha():
            # Work out where the alphabet starts for this letter's case
            start = ord("A") if char.isupper() else ord("a")
            # ord() gives the letter's number (A=65, B=66 ...).
            # Subtract the start so A=0, B=1 ... Z=25, add the shift,
            # then use % 26 to wrap around from Z back to A.
            shifted = (ord(char) - start + shift) % 26
            # chr() turns the number back into a letter
            result += chr(start + shifted)
        else:
            # Leave spaces, numbers and punctuation alone
            result += char
    return result


# ---------------------------------------------------------------
# XOR cipher
# ---------------------------------------------------------------




def xor_encrypt(text, key):
    """Scramble text with a key. Returns the result as a hex string."""
    hex_output = ""
    for i, char in enumerate(text):
        # Pick a key character, repeating the key if the text is longer
        key_char = key[i % len(key)]
        # ^ is XOR: it flips the bits wherever the two numbers differ
        scrambled = ord(char) ^ ord(key_char)
        # Store as 4 hex digits so every character has the same width
        hex_output += format(scrambled, "04x")
    return hex_output


def xor_decrypt(hex_text, key):
    """Reverse xor_encrypt. XOR with the same key gives back the original."""
    result = ""
    # Every character was stored as 4 hex digits, so read 4 at a time
    for i in range(0, len(hex_text), 4):
        number = int(hex_text[i:i + 4], 16)    # hex text -> number
        key_char = key[(i // 4) % len(key)]    # same key character as before
        result += chr(number ^ ord(key_char))  # XOR again to undo it
    return result


# ---------------------------------------------------------------
# Smenu
# ---------------------------------------------------------------
def main():
    while True:
        print("\n1) Caesar encrypt")
        print("2) Caesar decrypt")
        print("3) XOR encrypt")
        print("4) XOR decrypt")
        print("5) Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            text = input("Message: ")
            shift = int(input("Shift (e.g. 3): "))
            print("Encrypted:", caesar(text, shift))

        elif choice == "2":
            text = input("Encrypted message: ")
            shift = int(input("Shift used: "))
            print("Decrypted:", caesar(text, -shift))  # negative = go backwards

        elif choice == "3":
            text = input("Message: ")
            key = input("Secret key: ")
            print("Encrypted:", xor_encrypt(text, key))

        elif choice == "4":
            text = input("Encrypted hex: ").strip()
            key = input("Secret key: ")
            try:
                print("Decrypted:", xor_decrypt(text, key))
            except ValueError:
                print("That doesn't look like valid encrypted text.")

        elif choice == "5":
            break
        else:
            print("Please pick 1-5.")


main()
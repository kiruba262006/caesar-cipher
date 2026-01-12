def encrypt(text, shift):
    result = ""
    shift = shift % 26
    for char in text:
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result
def decrypt(text, shift):
    result = ""
    shift = shift % 26
    for char in text:
        if char.isalpha():
            base = ord('a') if char.islower() else ord('A')
            result += chr((ord(char) - base - shift) % 26 + base)
        else:
            result += char
    return result
def main():
    print("---- Caesar Cipher Program ----")
    while True:
        choice = input("\nDo you want to (e)ncrypt, (d)ecrypt or (q)uit? ").lower()
        if choice == 'q':
            print("Goodbye!")
            break
        elif choice in ['e', 'd']:
            text = input("Enter message: ")
            shift = int(input("Enter shift value: "))
            if choice == 'e':
                print("Result:", encrypt(text, shift))
            else:
                print("Result:", decrypt(text, shift))
        else:
            print("Invalid choice. Please enter e, d, or q.")
main()

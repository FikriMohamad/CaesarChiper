def caesar_cipher(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            # Menentukan apakah huruf besar atau kecil
            start = ord('A') if char.isupper() else ord('a')
            # Proses enkripsi
            encrypted_char = chr((ord(char) - start + shift) % 26 + start)
            result += encrypted_char
        else:
            # Jika bukan huruf, langsung ditambahkan
            result += char

    return result


# Program utama
plaintext = input("Masukkan Plain Text: ")
shift = int(input("Masukkan nilai Shift: "))

ciphertext = caesar_cipher(plaintext, shift)
print("Cipher Text:", ciphertext)

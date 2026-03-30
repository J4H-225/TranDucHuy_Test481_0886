class TranspositionCipher:
    def __init__(self):
        pass

    def encrypt(self, text, key):
        ciphertext = [''] * key
        for column in range(key):
            pointer = column
            while pointer < len(text):
                ciphertext[column] += text[pointer]
                pointer += key
        return ''.join(ciphertext)
    
    def decrypt(self, text, key):
        decrypted_text = [''] * key
        row, col = 0, 0
        for symbol in text:
            decrypted_text[col] += symbol
            col += 1
            if col == key or (col == key - 1 and row >= len(text) % key):
                col = 0
                row += 1
        return ''.join(decrypted_text)
def encryption(text, shift, encrypt=True):
    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift

    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)


def encrypt(text, shift):
    return encryption(text, shift)


def decrypt(text, shift):
    return encryption(text, shift, False)

original_text  = "im a human"
encrypting_text = encrypt(original_text, 1)
encrypted_text = encrypting_text
decrypted_text = decrypt(encrypted_text, 1)
print(f'original text: {original_text}')
print(f'result of encryption: {encrypting_text}')
print(f'Trying to decrypt: {encrypted_text}')
print(f'result of decryption: {decrypted_text}')




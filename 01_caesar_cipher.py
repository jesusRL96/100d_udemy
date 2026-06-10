import string

# Spanish alphabet including ñ
ALPHABET = list(string.ascii_lowercase[:14] + "ñ" + string.ascii_lowercase[14:])
ALPHABET_SIZE = len(ALPHABET)


def encode_word(word: str, shifted_alphabet: list[str]) -> str:
    """Encode a word using the given shifted alphabet."""
    encoded_word = ""
    for c in word:
        try:
            index = ALPHABET.index(c)
            encoded_word += shifted_alphabet[index]
        except ValueError:
            encoded_word += c
    return encoded_word


def decode_word(word: str, shifted_alphabet: list[str]) -> str:
    """Decode a word by reversing the Caesar shift."""
    decoded_word = ""
    for c in word:
        try:
            index = shifted_alphabet.index(c)
            decoded_word += ALPHABET[index]
        except ValueError:
            decoded_word += c
    return decoded_word


def build_shifted_alphabet(shift: int) -> list[str]:
    """Build a shifted version of the alphabet by the given offset."""
    shift = shift % ALPHABET_SIZE  # Normalize shifts larger than the alphabet
    return ALPHABET[shift:] + ALPHABET[:shift]


if __name__ == "__main__":
    # Get shift value
    while True:
        raw_shift = input("Number for shift in alphabet position: ")
        try:
            shift = int(raw_shift)
            break
        except ValueError:
            print(f"Invalid input '{raw_shift}'. Please enter an integer.")

    shifted_alphabet = build_shifted_alphabet(shift)

    print(f"Original alphabet:  {''.join(ALPHABET)}")
    print(f"Shifted alphabet:   {''.join(shifted_alphabet)}")

    # Encode
    word = input("Type a word to encode using the shifted alphabet: ").lower()
    encoded_word = encode_word(word, shifted_alphabet)
    print(f"Original: {word}  Encoded: {encoded_word}")

    # Decode
    decoded_word = decode_word(encoded_word, shifted_alphabet)
    print(f"Decoded back: {decoded_word}")

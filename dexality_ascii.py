symbols = {"00000001": "a", "00000011": "b", "00000111": "c", "00000101": "d", "00000110": "e", "00001111": "f"}
def get_symbol(char):
    global symbols
    return symbols.get(char)
def whisper_cipher(text: str, shift: int) -> str:
    """Desplaza las letras del texto según shift (cifrado César)."""
    result: list[str] = []

    for char in text:
        if "a" <= char <= "z":
            # Desplazamos dentro del rango a-z (26 letras)
            offset = (ord(char) - ord("a") + shift) % 26
            result.append(chr(ord("a") + offset))
        elif "A" <= char <= "Z":
            # Desplazamos dentro del rango A-Z manteniendo mayúsculas
            offset = (ord(char) - ord("A") + shift) % 26
            result.append(chr(ord("A") + offset))
        else:
            # Los caracteres no alfabéticos permanecen iguales
            result.append(char)

    return "".join(result)


if __name__ == "__main__":
    print(whisper_cipher("Hello, World!", 3))   # Khoor, Zruog!
    print(whisper_cipher("xyz XYZ", 3))         # abc ABC
    print(whisper_cipher("abc", -1))            # zab
    print(whisper_cipher("Hello!", 26))         # Hello!
    print(whisper_cipher("123 !@#", 5))         # 123 !@#
    print(whisper_cipher("", 5))                # (vacío)

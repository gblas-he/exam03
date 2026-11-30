def anagram(s1: str, s2: str) -> bool:
    """Comprueba si dos cadenas son anagramas ignorando espacios y mayúsculas."""
    # Quitamos espacios, pasamos a minúsculas y ordenamos los caracteres
    clean1 = sorted(char.lower() for char in s1 if not char.isspace())
    clean2 = sorted(char.lower() for char in s2 if not char.isspace())

    # Son anagramas si tienen exactamente los mismos caracteres y cantidades
    return clean1 == clean2


if __name__ == "__main__":
    print(anagram("listen", "silent"))              # True
    print(anagram("Astronomer", "Moon starer"))     # True
    print(anagram("Roma", "a m o r"))               # True
    print(anagram("   ", ""))                       # True
    print(anagram("hello", "world"))                # False
    print(anagram("aab", "abb"))                    # False

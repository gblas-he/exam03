def string_permutation_checker(s1: str, s2: str) -> bool:
    """Comprueba si s1 y s2 son permutaciones (mismos caracteres y frecuencias)."""
    # Si tienen distinta longitud, no pueden ser permutaciones
    if len(s1) != len(s2):
        return False

    # Contamos la frecuencia de cada carácter en s1 (distingue mayúsculas)
    counts: dict[str, int] = {}
    for char in s1:
        counts[char] = counts.get(char, 0) + 1

    # Restamos los caracteres de s2; si alguno no existe o sobra, es False
    for char in s2:
        if counts.get(char, 0) == 0:
            return False
        counts[char] -= 1

    return True


if __name__ == "__main__":
    print(string_permutation_checker("abc", "cba"))       # True
    print(string_permutation_checker("a b!", "!b a"))     # True
    print(string_permutation_checker("", ""))             # True
    print(string_permutation_checker("Abc", "abc"))       # False
    print(string_permutation_checker("a b", "ab"))        # False
    print(string_permutation_checker("aab", "abb"))       # False

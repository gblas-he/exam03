def inter(s1: str, s2: str) -> str:
    """Devuelve los caracteres comunes a s1 y s2, sin repetir y en orden de s1."""
    chars_s2 = set(s2)
    seen: set[str] = set()
    result: list[str] = []

    for char in s1:
        # Añadimos el carácter solo si está en s2 y aún no se ha guardado
        if char in chars_s2 and char not in seen:
            seen.add(char)
            result.append(char)

    return "".join(result)


if __name__ == "__main__":
    print(inter("padinton", "paqefwtdjetyiytjneytjoeyjnejeyj"))  # padinto
    print(inter("ddf6vewg64f", "gtwthgdwthdwfteewhrtag6h4ffdhsd"))  # df6ewg4
    print(inter("rien", "cette phrase ne cache rien"))  # rien
    print(inter("aaa", "a"))  # a
    print(inter("", "abc"))  # (vacío)

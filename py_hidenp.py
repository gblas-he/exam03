def hidenp(small: str, big: str) -> bool:
    """Comprueba si 'small' es una subsecuencia de 'big'."""
    i = 0
    for char in big:
        # Avanzamos en 'small' cada vez que encontramos el carácter esperado
        if i < len(small) and char == small[i]:
            i += 1
        # Si ya completamos toda la cadena 'small', devolvemos True
        if i == len(small):
            return True

    # También cubre el caso en que 'small' está vacía
    return i == len(small)


if __name__ == "__main__":
    print(hidenp("fgex.;", "tyf34gdgf;'ektufjhgdgex.;.;rtjynur6"))  # True
    print(hidenp("abc", "2altrb53c.sse"))                           # True
    print(hidenp("", "cualquier cosa"))                             # True
    print(hidenp("", ""))                                           # True
    print(hidenp("abc", "btarc"))                                   # False
    print(hidenp("abc", "AbC"))                                     # False
    print(hidenp("a", ""))                                          # False

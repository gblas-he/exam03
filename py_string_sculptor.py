def string_sculptor(text: str) -> str:
    """Alterna minúscula/mayúscula solo en letras; el resto queda igual."""
    result: list[str] = []
    make_upper = False  # La primera letra siempre va en minúscula

    for char in text:
        if char.isalpha():
            result.append(char.upper() if make_upper else char.lower())
            make_upper = not make_upper
        else:
            # Los caracteres no alfabéticos no alteran la alternancia
            result.append(char)

    return "".join(result)


if __name__ == "__main__":
    print(string_sculptor("Hello World!"))   # hElLo WoRlD!
    print(string_sculptor("a1b2c3d"))        # a1B2c3D
    print(string_sculptor("PYTHON"))         # pYtHoN
    print(string_sculptor("123!@#"))         # 123!@#
    print(string_sculptor(""))               # (vacío)

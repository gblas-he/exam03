def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    """Convierte un número entre bases (2 a 36), o devuelve 'ERROR'."""
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    # Validamos que ambas bases sean enteros dentro del rango [2, 36]
    if (
        isinstance(from_base, bool)
        or isinstance(to_base, bool)
        or not isinstance(from_base, int)
        or not isinstance(to_base, int)
        or not (2 <= from_base <= 36)
        or not (2 <= to_base <= 36)
    ):
        return "ERROR"

    if not isinstance(number, str) or not number:
        return "ERROR"

    # Gestionamos signo negativo opcional
    negative = False
    num_str = number.upper()
    if num_str[0] == "-":
        negative = True
        num_str = num_str[1:]
        if not num_str:
            return "ERROR"

    # Convertimos a base 10 comprobando que cada dígito pertenezca a from_base
    valid_digits = digits[:from_base]
    value = 0
    for char in num_str:
        if char not in valid_digits:
            return "ERROR"
        value = value * from_base + valid_digits.index(char)

    if value == 0:
        return "0"

    # Convertimos de base 10 a la base destino por divisiones sucesivas
    result: list[str] = []
    while value > 0:
        result.append(digits[value % to_base])
        value //= to_base

    converted = "".join(reversed(result))
    return f"-{converted}" if negative else converted


if __name__ == "__main__":
    print(number_base_converter("1010", 2, 10))    # 10
    print(number_base_converter("255", 10, 16))    # FF
    print(number_base_converter("ff", 16, 2))      # 11111111
    print(number_base_converter("Z", 36, 10))      # 35
    print(number_base_converter("35", 10, 36))     # Z
    print(number_base_converter("0", 10, 2))       # 0
    print(number_base_converter("-42", 10, 2))     # -101010
    print(number_base_converter("102", 2, 10))     # ERROR
    print(number_base_converter("10", 1, 10))      # ERROR
    print(number_base_converter("10", 10, 37))     # ERROR
    print(number_base_converter("", 10, 2))        # ERROR

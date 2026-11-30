def bracket_validator(s: str) -> bool:
    """Comprueba si los paréntesis (), [], {} están bien emparejados."""
    pairs = {")": "(", "]": "[", "}": "{"}
    opening = set(pairs.values())
    stack: list[str] = []

    for char in s:
        if char in opening:
            # Guardamos cada paréntesis de apertura en la pila
            stack.append(char)
        elif char in pairs:
            # Si es de cierre, debe coincidir con el último abierto
            if not stack or stack.pop() != pairs[char]:
                return False

    # Es válido solo si no quedaron paréntesis sin cerrar
    return not stack


# if __name__ == "__main__":
#     print(bracket_validator("()[]{}"))          # True
#     print(bracket_validator("{[()]}"))          # True
#     print(bracket_validator("hola (mundo)"))    # True
#     print(bracket_validator("sin parentesis"))  # True
#     print(bracket_validator(""))                # True
#     print(bracket_validator("([)]"))            # False
#     print(bracket_validator("("))               # False
#     print(bracket_validator(")"))               # False


def pattern_tracker(text: str) -> int:
    """Cuenta pares de dígitos adyacentes donde el segundo es uno mayor."""
    count = 0
    for i in range(len(text) - 1):
        first = text[i]
        second = text[i + 1]
        # Comprobamos que ambos sean dígitos (0-9) y consecutivos crecientes
        if "0" <= first <= "9" and "0" <= second <= "9":
            if int(second) == int(first) + 1:
                count += 1
    return count


if __name__ == "__main__":
    print(pattern_tracker("123"))         # 2  (12, 23)
    print(pattern_tracker("a12b34c"))     # 2  (12, 34)
    print(pattern_tracker("8901"))        # 2  (89, 01; 90 no cuenta)
    print(pattern_tracker("90"))          # 0
    print(pattern_tracker("1a2b3"))       # 0  (no son adyacentes)
    print(pattern_tracker("321"))         # 0
    print(pattern_tracker(""))            # 0

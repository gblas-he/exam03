def twist_sequence(arr: list[int], k: int) -> list[int]:
    """Rota una lista a la derecha k posiciones sin modificar la original."""
    # Si la lista está vacía, devolvemos una lista vacía
    if not arr:
        return []

    # Normalizamos k por si es mayor que la longitud (o negativo)
    k %= len(arr)
    if k == 0:
        return list(arr)

    # Movemos los últimos k elementos al principio
    return arr[-k:] + arr[:-k]


if __name__ == "__main__":
    print(twist_sequence([1, 2, 3, 4, 5], 2))    # [4, 5, 1, 2, 3]
    print(twist_sequence([1, 2, 3, 4, 5], 7))    # [4, 5, 1, 2, 3]
    print(twist_sequence([1, 2, 3], 0))          # [1, 2, 3]
    print(twist_sequence([1, 2, 3], 3))          # [1, 2, 3]
    print(twist_sequence([1, 2, 3, 4], -1))      # [2, 3, 4, 1]
    print(twist_sequence([], 3))                 # []

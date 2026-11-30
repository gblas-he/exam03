def cryptic_sorter(strings: list[str]) -> list[str]:
    """Ordena cadenas por longitud, orden alfabético y número de vocales."""
    def get_key(s: str) -> tuple[int, str, int]:
        # 1. Longitud, 2. Alfabético (minúsculas), 3. Cantidad de vocales
        lower = s.lower()
        vowels = sum(1 for c in lower if c in "aeiou")
        return (len(s), lower, vowels)

    def merge_sort(items: list[str]) -> list[str]:
        # Caso base: una lista vacía o de 1 elemento ya está ordenada
        if len(items) <= 1:
            return list(items)

        # Dividimos la lista en dos mitades y ordenamos cada una
        mid = len(items) // 2
        left = merge_sort(items[:mid])
        right = merge_sort(items[mid:])

        # Mezclamos ambas mitades en orden
        merged: list[str] = []
        i = 0
        j = 0
        while i < len(left) and j < len(right):
            if get_key(left[i]) <= get_key(right[j]):
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged

    return merge_sort(strings)


if __name__ == "__main__":
    print(cryptic_sorter(["Banana", "apple", "pear", "a", "", "Kiwi"]))
    print(cryptic_sorter([]))
    print(cryptic_sorter(["b!", "A@", "a#", ""]))
    print(cryptic_sorter(["Dog", "cat", "bat", "Ant"]))

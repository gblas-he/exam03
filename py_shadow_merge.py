def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
    """Fusiona dos listas ordenadas en una sola lista ordenada."""
    merged: list[int] = []
    i = 0
    j = 0

    # Comparamos elemento a elemento y añadimos el menor
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1

    # Añadimos los elementos que sobren de cualquiera de las dos listas
    merged.extend(list1[i:])
    merged.extend(list2[j:])
    return merged


if __name__ == "__main__":
    print(shadow_merge([1, 3, 5], [2, 4, 6]))        # [1, 2, 3, 4, 5, 6]
    print(shadow_merge([1, 2, 2], [2, 3]))           # [1, 2, 2, 2, 3]
    print(shadow_merge([-5, 0, 10], [-3, 2]))        # [-5, -3, 0, 2, 10]
    print(shadow_merge([], [1, 2, 3]))               # [1, 2, 3]
    print(shadow_merge([], []))                      # []

def mirror_matrix(matrix: list[list[int]]) -> list[list[int]]:
    """Devuelve una nueva matriz 2D con cada fila invertida."""
    # Construimos una nueva matriz con una copia invertida de cada fila
    return [row[::-1] for row in matrix]


if __name__ == "__main__":
    m1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print(mirror_matrix(m1))        # [[3, 2, 1], [6, 5, 4], [9, 8, 7]]
    print("Original:", m1)          # Sin modificar

    m2 = [[1, 2, 3, 4], [5, 6, 7, 8]]
    print(mirror_matrix(m2))        # [[4, 3, 2, 1], [8, 7, 6, 5]]

    print(mirror_matrix([]))        # []
    print(mirror_matrix([[42]]))    # [[42]]

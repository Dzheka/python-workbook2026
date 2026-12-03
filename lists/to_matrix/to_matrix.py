def to_matrix(numbers: list[int], rows: int, cols: int) -> list[list[int]]:
    matrix = []
    for row_number in range(rows):
        start = row_number * cols
        end = start + cols
        matrix.append(numbers[start:end])
    return matrix


if __name__ == "__main__":
    print(to_matrix([2, 3, 5, 7, 11, 13], 2, 3))
    print(to_matrix([2, 3, 5, 7], 2, 2))

def to_matrix(numbers, rows, cols):
    return [numbers[i * cols:(i + 1) * cols] for i in range(rows)]

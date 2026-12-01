from lists.to_matrix.to_matrix import to_matrix


def to3x3matrix(string):
    return to_matrix([int(item) for item in string.split()], 3, 3)

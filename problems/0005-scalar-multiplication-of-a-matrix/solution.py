def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    r, c = len(matrix), len(matrix[0])
    return [
        [scalar * matrix[x][y] for y in range(c)]
        for x in range(r)
    ]
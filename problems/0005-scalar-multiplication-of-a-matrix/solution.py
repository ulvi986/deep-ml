def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    list1 = []
    for i in matrix:
        sum1 = 0
        row = []
        for j in i:
            sum1 = j * scalar
            row.append(sum1)
        list1.append(row)
    return list1
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    #a = a.tolist()
    #b = b.tolist()

    if len(a[0]) != len(b):
        return -1

    list1 = []

    for i in range(len(a)):
        sum = 0
        for j, f in zip(a[i], b):
            sum += (j * f)
        list1.append(sum)

    return list1
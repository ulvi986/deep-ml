def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    sum1 = 0
    count = 0
    means = []
    if mode == 'column':
        for i in range(len(matrix[0])):
            sum1 = 0
            count = 0
            for j in range(len(matrix)):
                sum1 += matrix[j][i]
                count += 1
            means.append(sum1 / count)
    else:
        for i in range(len(matrix)):
            sum1 = 0
            count =0 
            for j in range(len(matrix[i])):
                sum1 += matrix[i][j]
                count += 1
            means.append(sum1 / count)
        
    return means
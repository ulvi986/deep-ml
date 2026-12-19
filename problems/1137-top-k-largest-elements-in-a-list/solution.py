def top_three_largest(values):
    # values: list of numbers
    # return the three largest values in descending order
    list2 = []
    for i in range(len(values)):
        if i == 3:
            break
        else:
            finding = max(values)
            list2.append(finding)
            values.remove(finding)
            
    return list2

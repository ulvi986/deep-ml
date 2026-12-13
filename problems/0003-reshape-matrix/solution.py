import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    flatten_version = []
    result = []
    for i in range(len(a)):
        for j in range(len(a[0])):
            flatten_version.append(a[i][j])
    rows, cols = new_shape
    #for i in range(0, rows):
    if len(flatten_version) != rows * cols:
        return []    
    else:
        for i in range(rows):
            result.append(flatten_version[:cols])
            del flatten_version[:cols]
        return result
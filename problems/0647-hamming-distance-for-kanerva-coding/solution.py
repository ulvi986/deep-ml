import numpy as np

def hamming_distance_kanerva(state: list, prototypes: list, threshold: int) -> tuple:
    """
    Compute Hamming distances and find active prototypes for Kanerva coding.

    Args:
        state: Binary state vector (list of 0s and 1s).
        prototypes: List of binary prototype vectors.
        threshold: Maximum Hamming distance for a prototype to be active.

    Returns:
        Tuple of (distances, active_indices).
    """
    list1 = []
    for i in prototypes:
        count = 0
        for c,d in zip(state, i):
            if c != d:
                count += 1
        list1.append(count)
        


    list2 = []
    for j in range(len(list1)):
        if list1[j] <= threshold:
            list2.append(j)
        
    return list1, list2
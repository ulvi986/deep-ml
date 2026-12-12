import numpy as np

# training -> training dataset
# samples -> dataset after the generating
# demeli diffusion modelimiz var ve onun ezberlenib oluub 
# olmadigini bilmek isteyirik
# ona gore de bele birsey edirik
# tamamdir
# diffusion models -> generating the videos
# biz burda olcuruk ki, meselen 100 seklimiz var idi
# biz generasiya etdik
# 20 si cox benzedi
# demeli bu pisdir

def memorised_fraction(samples, train, k=1/3):
    """Return (f_mem, flags, nearest) for the nearest / second-nearest ratio test."""
    if len(train) < 2:
        raise ValueError

    if len(samples) == 0:
        return (0.0, [], [])

    list2 = []
    list3 = []

    for j in range(len(samples)):
        list1 = []

        for i in range(len(train)):
            distance = np.sqrt(np.sum(abs(samples[j] - train[i]) ** 2))
            list1.append((distance, i))

        list1 = sorted(list1)
        list1 = list1[:2]

        list3.append(list1[0][1])

        if list1[1][0] != 0 and list1[0][0] / list1[1][0] < k:
            list2.append(True)
        else:
            list2.append(False)

    duzgun = 0

    for i in list2:
        if i == True:
            duzgun += 1

    return (duzgun / len(list2), list2, list3)
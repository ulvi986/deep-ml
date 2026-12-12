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

    goturulmus_samplelerin_sayi = 0
    list2 = []
    list3 = []

    for j in range(len(samples)):
        list1 = []

        for i in range(len(train)):
            list1.append((np.linalg.norm(samples[j] - train[i]), i))

        list1 = sorted(list1)
        list1 = list1[:2]

        list3.append(list1[0][1])

        if list1[0][0] < k * list1[1][0]:
            list2.append(True)
            goturulmus_samplelerin_sayi += 1
        else:
            list2.append(False)

    return (goturulmus_samplelerin_sayi / len(samples), list2, list3)
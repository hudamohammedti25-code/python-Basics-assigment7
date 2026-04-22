rows2, cols2 = 4, 5

for i in range(rows2):
    for j in range(cols2):
        if j == 2 or (i in [1, 2] and j in [1, 2, 3]):
            print("0", end=" ")
        else:
            print("X", end=" ")
    print()

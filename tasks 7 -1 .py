rows1, cols1 = 4, 5
mid_col = 2 

for i in range(rows1):
    for j in range(cols1):
        if j == mid_col:
            print("0", end=" ")
        else:
            print("X", end=" ")
    print()
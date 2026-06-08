'''
3) X Star Pattern
    *   *
     * *
      *
     * *
    *   *'''
n = 5

for row in range(1, n + 1):
    print()
    for col in range(1, n + 1):

        if row == col or row + col == n + 1:
            print("*", end="")
        else:
            print(" ", end="")

 
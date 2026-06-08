'''7) Reverse Number Triangle
    - - - -
    2 - - -
    4 3 - -
    6 5 4 -
    8 7 6 5
'''

n = int(input("Enter N = "))

for i in range(1, n + 1):

    # Print dashes
    for j in range(1, n - i + 1):
        print("- ", end="")

    # Starting number
    num = i * 2

    k = 1
    while k <= i:
        print(num, end=" ")
        num -= 1
        k += 1

    print()
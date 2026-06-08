'''
12) Hollow Diamond Numbers
       1
      2 2
     3   3
    4     4
     3   3
      2 2
       1'''

n = int(input("Enter number: "))

# Upper part
for row in range(1, n + 1):
    print()
    # Spaces
    for space in range(n - row):
        print(" ", end="")

    # Numbers
    for col in range(1, 2 * row):

        if col == 1 or col == 2 * row - 1:
            print(row, end="")
        else:
            print(" ", end="")

for row in range(n-1,0,-1):
    print()
    # Spaces
    for space in range(n - row):
        print(" ", end="")

    # Numbers
    for col in range(1, 2 * row):

        if col == 1 or col == 2 * row - 1:
            print(row, end="")
        else:
            print(" ", end="")
   


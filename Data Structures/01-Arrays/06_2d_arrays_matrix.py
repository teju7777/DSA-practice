# 2D array: a list of rows, also called a matrix
a = [[1, 2],
     [3, 4]]
b = [[5, 6],
     [7, 8]]
n = 2    # both are 2 x 2

# Read one value: a[row][column]
print("Row 0, column 1:", a[0][1])

# Addition: add values in the same position
add = [[0, 0], [0, 0]]
for i in range(n):
    for j in range(n):
        add[i][j] = a[i][j] + b[i][j]
print("Addition:", add)

# Transpose: rows become columns
transpose = [[0, 0], [0, 0]]
for i in range(n):
    for j in range(n):
        transpose[j][i] = a[i][j]
print("Transpose of a:", transpose)

# Multiplication: row of a with column of b
multiply = [[0, 0], [0, 0]]
for i in range(n):
    for j in range(n):
        for k in range(n):
            multiply[i][j] += a[i][k] * b[k][j]
print("Multiplication:", multiply)

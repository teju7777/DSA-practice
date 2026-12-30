# Prefix sum: store running totals, then find any range sum quickly
arr = [2, 4, 6, 8, 10]

prefix = [0]
for value in arr:
    prefix.append(prefix[-1] + value)
print("Prefix sum:", prefix)

# Sum from index 1 to 3 (4 + 6 + 8)
left = 1
right = 3
print("Sum from 1 to 3:", prefix[right + 1] - prefix[left])

# Difference array: add a value to a whole range quickly
# Add 5 to index 1 to 3 of [0, 0, 0, 0, 0]
size = 5
diff = [0] * (size + 1)
diff[left] += 5         # start adding 5 here
diff[right + 1] -= 5    # stop adding 5 here
print("Difference array:", diff)

result = []
total = 0
for i in range(size):
    total += diff[i]
    result.append(total)
print("After update:", result)

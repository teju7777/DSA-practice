# Kadane's algorithm: largest sum of a continuous part of the array
arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

current_sum = arr[0]
max_sum = arr[0]

for i in range(1, len(arr)):
    # Start again from this number, or add it to the running sum
    current_sum = max(arr[i], current_sum + arr[i])

    # Remember the largest sum so far
    max_sum = max(max_sum, current_sum)
    print("Number:", arr[i], "Current:", current_sum, "Largest:", max_sum)

print("Largest subarray sum:", max_sum)

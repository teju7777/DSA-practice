# Sliding window: find the largest sum of 3 numbers in a row
arr = [2, 1, 5, 1, 3, 2]
k = 3

# Sum of the first window
window_sum = sum(arr[:k])
max_sum = window_sum
print("Window:", arr[:k], "Sum:", window_sum)

# Slide the window one step at a time
for i in range(k, len(arr)):
    window_sum += arr[i]        # add the new number
    window_sum -= arr[i - k]    # remove the old number
    print("Window:", arr[i - k + 1:i + 1], "Sum:", window_sum)

    if window_sum > max_sum:
        max_sum = window_sum

print("Largest sum:", max_sum)

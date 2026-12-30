# Two pointers: find two numbers that add up to the target
# The array must be sorted
arr = [1, 3, 4, 6, 8, 11]
target = 10

left = 0
right = len(arr) - 1
found = False

while left < right:
    total = arr[left] + arr[right]
    print(arr[left], "+", arr[right], "=", total)

    if total == target:
        found = True
        break
    elif total < target:
        left += 1      # need a bigger sum
    else:
        right -= 1     # need a smaller sum

if found:
    print("Pair found:", arr[left], "and", arr[right])
else:
    print("No pair found")

# Array rotation: move every number k places
arr = [1, 2, 3, 4, 5]
k = 2
k = k % len(arr)    # in case k is bigger than the array

# Method 1: cut the array and join the parts
right_rotation = arr[-k:] + arr[:-k]
left_rotation = arr[k:] + arr[:k]
print("Right rotation:", right_rotation)
print("Left rotation:", left_rotation)

# Method 2: right rotation by reversing 3 times
arr.reverse()
print("Reverse all:", arr)

arr[:k] = arr[:k][::-1]
print("Reverse first k:", arr)

arr[k:] = arr[k:][::-1]
print("Reverse the rest:", arr)

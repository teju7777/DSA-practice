# Static array: fixed size, we only change the values
static_array = [0] * 3
static_array[0] = 10
static_array[1] = 20
static_array[2] = 30
print("Static array:", static_array)

# There is no 4th place, so this gives an error
try:
    static_array[3] = 40
except IndexError:
    print("Static array is full")

# Dynamic array: grows when we add values
dynamic_array = []
dynamic_array.append(10)
dynamic_array.append(20)
dynamic_array.append(30)
dynamic_array.append(40)
print("Dynamic array:", dynamic_array)
print("Size:", len(dynamic_array))

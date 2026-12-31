# Path compression: after finding the leader,
# connect every item on the way directly to it

# A long chain: 4 -> 3 -> 2 -> 1 -> 0
parent = [0, 0, 1, 2, 3]


def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])    # point straight to the leader
    return parent[x]


print("Before:", parent)
print("Leader of 4:", find(4))
print("After:", parent)

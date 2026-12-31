# Kruskal's algorithm: connect all points with the lowest total cost
# Take the cheapest edge first, and skip it if it makes a cycle

n = 4
# Each edge is (cost, from, to)
edges = [(10, 0, 1), (6, 0, 2), (5, 0, 3), (15, 1, 3), (4, 2, 3)]

parent = list(range(n))
size = [1] * n


def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]


def union(a, b):
    a = find(a)
    b = find(b)
    if a == b:
        return False       # already connected
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]
    return True


edges.sort()               # cheapest edge first
total = 0
for cost, a, b in edges:
    if union(a, b):
        total += cost
        print("Take", a, "-", b, "cost", cost)
    else:
        print("Skip", a, "-", b, "(makes a cycle)")

print("Total cost:", total)

# Connected components: count the separate groups in a graph

n = 6
edges = [(0, 1), (1, 2), (3, 4)]

parent = list(range(n))


def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]


count = n                  # at first, every point is its own group
for a, b in edges:
    root_a = find(a)
    root_b = find(b)
    if root_a != root_b:
        parent[root_b] = root_a
        count -= 1         # two groups became one

# Collect the points of each group
groups = {}
for x in range(n):
    groups.setdefault(find(x), []).append(x)

print("Number of groups:", count)
print("Groups:", list(groups.values()))

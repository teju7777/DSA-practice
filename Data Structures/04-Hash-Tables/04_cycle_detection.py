# Cycle detection in an undirected graph
# If both ends of an edge are already in one group, it makes a cycle


def has_cycle(n, edges):
    parent = list(range(n))

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    for a, b in edges:
        root_a = find(a)
        root_b = find(b)
        if root_a == root_b:
            return True
        parent[root_b] = root_a
    return False


print("0-1, 1-2, 2-0:", has_cycle(3, [(0, 1), (1, 2), (2, 0)]))
print("0-1, 1-2, 2-3:", has_cycle(4, [(0, 1), (1, 2), (2, 3)]))

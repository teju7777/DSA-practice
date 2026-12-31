# Disjoint Set Union (DSU): keeps items in separate groups
# find(x)     -> gives the leader (root) of x's group
# union(a, b) -> joins the groups of a and b

n = 5
parent = list(range(n))    # at first, everyone is their own leader
size = [1] * n             # number of items in each group


def find(x):
    while parent[x] != x:
        x = parent[x]
    return x


# Union by size: the smaller group joins the bigger group
def union_by_size(a, b):
    a = find(a)
    b = find(b)
    if a == b:
        return             # already in the same group
    if size[a] < size[b]:
        a, b = b, a        # make a the bigger group
    parent[b] = a
    size[a] += size[b]


union_by_size(0, 1)
union_by_size(2, 3)
union_by_size(0, 2)
print("Union by size")
print("Parent:", parent)
print("Size of the group with 3:", size[find(3)])
print("Are 1 and 3 together?", find(1) == find(3))
print("Are 1 and 4 together?", find(1) == find(4))

# Start again for union by rank
parent = list(range(n))
rank = [0] * n             # rank is roughly the height of the tree


# Union by rank: the shorter tree joins the taller tree
def union_by_rank(a, b):
    a = find(a)
    b = find(b)
    if a == b:
        return
    if rank[a] < rank[b]:
        a, b = b, a        # make a the taller tree
    parent[b] = a
    if rank[a] == rank[b]:
        rank[a] += 1       # same height, so the tree grows by 1


union_by_rank(0, 1)
union_by_rank(2, 3)
union_by_rank(0, 2)
print("Union by rank")
print("Parent:", parent)
print("Rank:", rank)

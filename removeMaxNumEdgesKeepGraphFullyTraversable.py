from typing import List


class UnionFind:
    def __init__(self, n):
        self.components = n
        self.parent = [i for i in range(n + 1)]
        self.rank = [1] * (n + 1)

    def find(self, p):
        while p != self.parent[p]:
            self.parent[p] = self.parent[self.parent[p]]
            p = self.parent[p]
        return p

    def union(self, a, b):
        parent_a = self.find(a)
        parent_b = self.find(b)
        if parent_a == parent_b:
            return 0
        if self.rank[parent_a] > self.rank[parent_b]:
            self.rank[parent_a] += self.rank[parent_b]
            self.parent[parent_b] = parent_a
        else:
            self.rank[parent_b] += self.rank[parent_a]
            self.parent[parent_a] = parent_b
        self.components -= 1
        return 1

    def isConnected(self):
        return self.components == 1


class Solution:
    def maxNumEdgesToRemove(self, n: int, edges: List[List[int]]) -> int:
        total_edges = len(edges)
        alice = UnionFind(n)
        bob = UnionFind(n)
        keep_edges = 0

        for edge_type, src, dst in edges:
            if edge_type == 3:
                keep_edges += (alice.union(src, dst) | bob.union(src, dst))

        for edge_type, src, dst in edges:
            if edge_type == 1:
                keep_edges += alice.union(src, dst)

        for edge_type, src, dst in edges:
            if edge_type == 2:
                keep_edges += bob.union(src, dst)

        if alice.isConnected() and bob.isConnected():
            remove_edges = total_edges - keep_edges
            return remove_edges
        else:
            return -1


# Time: O(E)
# Space: O(n)

sn = Solution()
print(sn.maxNumEdgesToRemove(n=4, edges=[[3, 1, 2], [3, 2, 3], [1, 1, 3], [1, 2, 4], [1, 1, 2], [2, 3, 4]]))
print(sn.maxNumEdgesToRemove(n=4, edges=[[3, 1, 2], [3, 2, 3], [1, 1, 4], [2, 1, 4]]))
print(sn.maxNumEdgesToRemove(n=4, edges=[[3, 2, 3], [1, 1, 2], [2, 3, 4]]))

from collections import defaultdict
from typing import List


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x) -> int:
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b) -> bool:
        parent_a = self.find(a)
        parent_b = self.find(b)
        if parent_a == parent_b:
            return False
        if self.rank[parent_a] > self.rank[parent_b]:
            self.parent[parent_b] = parent_a
            self.rank[parent_a] += self.rank[parent_b]
        else:
            self.parent[parent_a] = parent_b
            self.rank[parent_b] += self.rank[parent_a]
        return True


class Solution:
    def numberOfGoodPaths(self, vals: List[int], edges: List[List[int]]) -> int:
        union_find = UnionFind(len(vals))
        adjacency_list = defaultdict(list)
        value_idx_map = defaultdict(list)

        for u, v in edges:
            adjacency_list[u].append(v)
            adjacency_list[v].append(u)

        for i, val in enumerate(vals):
            value_idx_map[val].append(i)

        res = 0
        sorted_vals = sorted(value_idx_map.keys())
        for val in sorted_vals:
            for i in value_idx_map[val]:
                for neighbor in adjacency_list[i]:
                    if vals[neighbor] <= vals[i]:
                        union_find.union(neighbor, i)
            count = defaultdict(int)
            for i in value_idx_map[val]:
                count[union_find.find(i)] += 1
                res += count[union_find.find(i)]
        return res


sn = Solution()
print(sn.numberOfGoodPaths(vals=[1, 3, 2, 1, 3], edges=[[0, 1], [0, 2], [2, 3], [2, 4]]))
print(sn.numberOfGoodPaths(vals=[1, 1, 2, 2, 3], edges=[[0, 1], [1, 2], [2, 3], [2, 4]]))
print(sn.numberOfGoodPaths([1], []))

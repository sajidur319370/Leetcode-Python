from typing import List


class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.size = [1] * n

    def find(self, p):
        while p != self.parent[p]:
            self.parent[p] = self.parent[self.parent[p]]
            p = self.parent[p]
        return p

    def union(self, x, y):
        px = self.find(x)
        py = self.find(y)
        if px == py:
            return False
        if self.size[px] > self.size[py]:
            self.parent[py] = px
            self.size[px] += self.size[py]
        else:
            self.parent[px] = py
            self.size[py] += self.size[px]
        return True


class Solution:
    def similar(self, a, b):
        diffs = []
        for i in range(len(a)):
            if a[i] != b[i]:
                diffs.append(i)
        if len(diffs) == 0:
            return True
        if len(diffs) == 2:
            i, j = diffs
            return a[i] == b[j] and a[j] == b[i]
        return False

    def numSimilarGroups(self, strs: List[str]) -> int:
        n = len(strs)
        uf = UnionFind(n)
        for i in range(n - 1):
            for j in range(i + 1, n):
                if self.similar(strs[i], strs[j]):
                    uf.union(i, j)
        all_parents = set()
        for i in range(n):
            p = uf.find(i)
            all_parents.add(p)
        return len(all_parents)


# Time complexity:O(N^2 * L)
# Space complexity: O(N)

sn = Solution()
print(sn.numSimilarGroups(strs=["tars", "rats", "arts", "star"]))
print(sn.numSimilarGroups(strs=["omv", "ovm"]))

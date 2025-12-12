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
    def equationsPossible(self, equations: List[str]) -> bool:
        uf = UnionFind(26)
        for eq in equations:
            if eq[1:3] == "==":
                a, b = ord(eq[0]) - ord('a'), ord(eq[3]) - ord('a')
                uf.union(a, b)
        for eq in equations:
            if eq[1:3] == "!=":
                a, b = ord(eq[0]) - ord('a'), ord(eq[3]) - ord('a')
                if uf.find(a) == uf.find(b):
                    return False
        return True


# Time: O(m)
# Space: O(1)

sn = Solution()
print(sn.equationsPossible(equations=["a==b", "b!=a"]))
print(sn.equationsPossible(equations=["a==b", "b==a"]))

class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)]

    def find(self, p):
        while self.parent[p] != p:
            self.parent[p] = self.parent[self.parent[p]]
            p = self.parent[p]
        return p

    def union(self, u, v):
        x = self.find(u)
        y = self.find(v)
        if x == y:
            return False
        if x < y:
            self.parent[y] = x
        else:
            self.parent[x] = y
        return True


class Solution:
    def smallestEquivalentString(self, s1: str, s2: str, baseStr: str) -> str:
        uf = UnionFind(26)
        n = len(s1)
        for i in range(n):
            u = ord(s1[i]) - ord("a")
            v = ord(s2[i]) - ord("a")
            uf.union(u, v)
        res = []
        for i in range(len(baseStr)):
            x = ord(baseStr[i]) - ord("a")
            p = uf.find(x)
            smallest_chr = chr(ord("a") + p)
            res.append(smallest_chr)
        return "".join(res)


# Time:  O(n + m)  n unions, m finds
# Space: O(26)

sn = Solution()
print(sn.smallestEquivalentString(s1="parker", s2="morris", baseStr="parser"))
print(sn.smallestEquivalentString(s1="hello", s2="world", baseStr="hold"))

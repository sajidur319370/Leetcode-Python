from typing import List


class BinaryIndexedTree:
    def __init__(self, n):
        self.tree = [0] * (n + 1)
        self.n = n

    def query(self, i):
        res = 0
        while i > 0:
            res = max(res, self.tree[i])
            i -= i & -i
        return res

    def update(self, i, val):
        while i <= self.n:
            self.tree[i] = max(self.tree[i], val)
            i += i & -i


class Solution:

    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        if not envelopes:  # handle empty input
            return 0
        envelopes.sort(key=lambda x: (x[0], -x[1]))
        height = [h for w, h in envelopes]
        unique_height = sorted(set(height))
        h_i_map = {h: i + 1 for i, h in enumerate(unique_height)}
        n = len(unique_height)
        bit = BinaryIndexedTree(n)
        for h in height:
            i = h_i_map[h]
            best = bit.query(i - 1) + 1
            # print("=====", bit.tree)
            bit.update(i, best)
            # print("===========", bit.tree)
        return bit.query(n)


# Time:	O(N* logN)
# Space: O(N)

sn = Solution()
print(sn.maxEnvelopes(envelopes=[[5, 4], [6, 4], [6, 7], [2, 3]]))
print(sn.maxEnvelopes(envelopes=[[1, 1], [1, 1], [1, 1]]))

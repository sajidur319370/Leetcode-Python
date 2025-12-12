from typing import List


class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()
        i = j = 0
        while i < len(g) and j < len(s):
            if s[j] >= g[i]:
                i += 1
            j += 1
        return i


sn = Solution()
print(sn.findContentChildren([1, 2, 3], [1, 1]))
print(sn.findContentChildren([1, 2, 3], [1, 2]))
print(sn.findContentChildren([1, 2, 3], [3]))
print(sn.findContentChildren([1, 2, 3], [4]))
print(sn.findContentChildren([2, 7, 8, 1], [1, 2, 3, 4, 5, 6, 7, 8]))

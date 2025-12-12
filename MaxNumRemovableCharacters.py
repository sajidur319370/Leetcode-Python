from typing import List


class Solution:
    def maximumRemovals(self, s: str, p: str, removable: List[int]) -> int:
        def is_subseq(str, sub):
            l1 = 0
            l2 = 0
            while l1 < len(str) and l2 < len(sub):
                if l1 in removed or str[l1] != sub[l2]:
                    l1 += 1
                    continue
                l1 += 1
                l2 += 1
            return l2 == len(p)

        res = 0
        l = 0
        r = len(removable) - 1
        while l <= r:
            m = (l + r) // 2
            removed = set(removable[:m + 1])
            if is_subseq(s, p):
                res = max(res, m + 1)
                l = m + 1
            else:
                r = m - 1
        return res


# Time: O(N*N)
# Space: O(1)

sn = Solution()
print(sn.maximumRemovals(s="abcacb", p="ab", removable=[3, 1, 0]))
print(sn.maximumRemovals(s="abcbddddd", p="abcd", removable=[3, 2, 1, 4, 5, 6]))

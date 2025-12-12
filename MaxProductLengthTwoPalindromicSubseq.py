class Solution:
    def maxProduct(self, s: str) -> int:
        n = len(s)
        len_map = {}
        for mask in range(1, 1 << n):
            subseq = ""
            for i in range(n):
                if mask & (1 << i):
                    subseq += s[i]
            if subseq == subseq[::-1]:
                len_map[mask] = len(subseq)
        res = 0
        for mask1 in len_map:
            for mask2 in len_map:
                if mask1 & mask2 == 0:
                    res = max(res, len_map[mask1] * len_map[mask2])
        return res


# Time: O(4^N)
# Space: O(2^N)

sn = Solution()
print(sn.maxProduct(s="leetcodecom"))

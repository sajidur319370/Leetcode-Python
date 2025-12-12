from typing import List


class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        partitions = []

        def backtrack(i):
            if i == len(s):
                res.append(partitions.copy())
            for j in range(i, len(s)):
                p = s[i:j + 1]
                if p == p[::-1]:  # palindrome check
                    partitions.append(p)
                    backtrack(j + 1)
                    partitions.pop()

        backtrack(0)
        return res


# Time Complexity: O(N* 2^N)
# Space Complexity: O(N*2^N)

sn = Solution()
print(sn.partition('aab'))

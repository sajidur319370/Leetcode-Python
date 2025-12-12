from typing import List


class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:
        pairs.sort(key=lambda x: x[1])

        curr_end = float('-inf')
        count = 0
        for left, right in pairs:
            if left > curr_end:
                count += 1
                curr_end = right
        return count


# Greedy
# Time:O(N*LogN)
# Space(1)


sn = Solution()
print(sn.findLongestChain(pairs=[[1, 2], [2, 3], [3, 4]]))
print(sn.findLongestChain(pairs=[[1, 2], [7, 8], [4, 5]]))

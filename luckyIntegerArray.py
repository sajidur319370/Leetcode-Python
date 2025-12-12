from collections import Counter
from typing import List


class Solution:
    def findLucky(self, arr: List[int]) -> int:
        cnt = Counter(arr)
        max_lucky = -1
        for item in cnt.values():
            if cnt[item] == item:
                max_lucky = max(max_lucky, item)
        return max_lucky


sn = Solution()
print(sn.findLucky([1]))
print(sn.findLucky([2, 2, 1, 5]))
print(sn.findLucky([2, 2, 3, 3, 3, 4, 5]))

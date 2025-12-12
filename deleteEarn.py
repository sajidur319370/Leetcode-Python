from collections import Counter
from typing import List


class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        count = Counter(nums)
        arr = sorted(list(set(nums)))
        print(arr)
        print(count)
        earn1, earn2 = 0, 0
        for i in range(len(arr)):

            currentEarn = arr[i] * count[arr[i]]

            if i > 0 and arr[i] == arr[i - 1] + 1:
                temp = earn2
                earn2 = max(currentEarn + earn1, earn2)
                earn1 = temp
            else:
                temp = earn2
                earn2 = currentEarn + earn2
                earn1 = temp

        return earn2


s = Solution()
print(s.deleteAndEarn([2, 2, 3, 3, 3, 4]))
print(s.deleteAndEarn([2, 3, 4]))

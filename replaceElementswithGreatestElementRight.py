from typing import List


class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        right_max = -1
        for i in range(len(arr) - 1, -1, -1):
            new_max = max(right_max, arr[i])
            arr[i] = right_max
            right_max = new_max
        return arr


# Time:O(N)
# SpaceO(1)

sn = Solution()
print(sn.replaceElements(arr=[17, 18, 5, 4, 6, 1]))
print(sn.replaceElements(arr=[400]))

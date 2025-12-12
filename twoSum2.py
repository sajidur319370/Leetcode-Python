from typing import List


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1

        sumTwo = 0
        while l < r:
            sumTwo = numbers[l] + numbers[r]
            if sumTwo == target:
                return [l + 1, r + 1]
            elif sumTwo < target:
                l += 1
            else:
                r -= 1


s = Solution()
print(s.twoSum([2, 7, 11, 15], 9))

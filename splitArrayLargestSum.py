from typing import List


class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def canSplit(largest):
            currentSum = 0
            arrayCount = 0
            for num in nums:
                currentSum += num
                if currentSum > largest:
                    currentSum = num
                    arrayCount += 1

            return arrayCount + 1 <= k

        res = 0
        left = max(nums)
        right = sum(nums)
        while left <= right:
            mid = left + ((right - left) // 2)
            if canSplit(mid):
                res = mid
                right = mid - 1
            else:
                left = mid + 1

        return res


s = Solution()
print(s.splitArray([7, 2, 5, 10, 18], 3))
print(
    s.splitArray(
        [
            1,
            2,
            3,
            4,
            5,
        ],
        3,
    )
)

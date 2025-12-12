from typing import List


class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        n = len(nums)
        nums.sort()
        answer = float("inf")
        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            low = i + 1
            high = n - 1
            while low < high:
                sum = nums[i] + nums[low] + nums[high]
                if abs(sum - target) < abs(answer - target):
                    answer = sum
                if sum == target:
                    return answer
                elif sum < target:
                    low += 1
                else:
                    high -= 1
        return answer


# Time: O(N*N)

sn = Solution()
print(sn.threeSumClosest([1, 0, -1, 0, -2, 2], 5))

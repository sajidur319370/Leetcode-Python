from typing import List


class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        s = sum(nums)
        if s % k != 0:
            return False

        target = s // k
        nums.sort(reverse=True)

        # Biggest number cannot exceed target
        if nums[0] > target:
            return False

        used = [False] * len(nums)

        def backtrack(start, k, current_sum):
            # If we formed k-1 subsets, last one must also be valid
            if k == 1:
                return True

            # Subset complete — start building next one
            if current_sum == target:
                return backtrack(0, k - 1, 0)

            prev = -1  # To skip duplicates in same level
            for i in range(start, len(nums)):
                if used[i]:
                    continue

                # Skip duplicate numbers
                if nums[i] == prev:
                    continue

                if current_sum + nums[i] > target:
                    continue

                used[i] = True

                if backtrack(i + 1, k, current_sum + nums[i]):
                    return True

                used[i] = False
                prev = nums[i]

                # Major pruning: If current_sum = 0 and
                # placing nums[i] doesn't work,
                # no need to try other numbers as starting point
                if current_sum == 0:
                    return False

            return False

        return backtrack(0, k, 0)


# Time Complexity:O(k · 2^n)
# Space Complexity:O(n)


sn = Solution()
print(sn.canPartitionKSubsets(nums=[4, 3, 2, 3, 5, 2, 1], k=4))
print(sn.canPartitionKSubsets(nums=[1, 2, 3, 4], k=3))

from typing import List


class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        stack = []
        next_greater = {}

        for num in nums2:
            while stack and num > stack[-1]:
                smaller = stack.pop()
                next_greater[smaller] = num
            stack.append(num)

        # Remaining numbers have no greater element
        for num in stack:
            next_greater[num] = -1

        return [next_greater[num] for num in nums1]


# Time: O(n + m)
# Space: O(n)

sn = Solution()
print(sn.nextGreaterElement(nums1=[4, 1, 2], nums2=[1, 3, 4, 2]))
print(sn.nextGreaterElement(nums1=[1, 2, 7], nums2=[1, 3, 7, 2, 5, 6, 8]))

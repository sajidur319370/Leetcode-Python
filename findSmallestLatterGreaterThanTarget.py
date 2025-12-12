from typing import List


class Solution:
    def nextGreatestLetter(self, letters: List[str], target: str) -> str:
        left = 0
        right = len(letters) - 1
        while left <= right:
            mid = (left + right) // 2
            if letters[mid] > target:
                right = mid - 1
            else:
                left = mid + 1
        return letters[left % len(letters)]


# Time:O(logN)
# Space:O(1)

sn = Solution()
print(sn.nextGreatestLetter(letters=["c", "f", "j"], target="a"))
print(sn.nextGreatestLetter(letters=["c", "f", "j"], target="c"))
print(sn.nextGreatestLetter(letters=["x", "x", "y", "y"], target="z"))
print(sn.nextGreatestLetter(letters=["a", "b", "c", "d"], target="a"))

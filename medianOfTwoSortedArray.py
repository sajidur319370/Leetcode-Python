from typing import List


class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        a, b = nums1, nums2
        len_a, len_b = len(a), len(b)
        if len_a > len_b:
            return self.findMedianSortedArrays(b, a)
        total_len = len_a + len_b
        half = total_len // 2
        l, r = 0, len_a - 1
        while True:
            a_mid = (l + r) // 2
            b_mid = half - a_mid - 2
            a_left = a[a_mid] if a_mid >= 0 else float("-inf")
            b_left = b[b_mid] if b_mid >= 0 else float("-inf")
            a_right = a[a_mid + 1] if (a_mid + 1) < len_a else float("inf")
            b_right = b[b_mid + 1] if (b_mid + 1) < len_b else float("inf")

            if a_left <= b_right and b_left <= a_right:
                if total_len % 2:
                    return min(a_right, b_right)
                else:
                    return (max(a_left, b_left) + min(a_right, b_right)) / 2
            elif a_left > b_right:
                r = a_mid - 1
            else:
                l = a_mid + 1


sn = Solution()
print(sn.findMedianSortedArrays([1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 7, 8]))
print(sn.findMedianSortedArrays([1, 2], [3, 4]))
print(sn.findMedianSortedArrays([1, 2], [3]))

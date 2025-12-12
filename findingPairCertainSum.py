from collections import Counter
from typing import List


class FindSumPairs:

    def __init__(self, nums1: List[int], nums2: List[int]):
        self.nums1 = nums1
        self.num2 = nums2
        self.cnt_2 = Counter(self.num2)

    def add(self, index: int, val: int) -> None:
        self.cnt_2[self.num2[index]] -= 1
        self.num2[index] += val
        self.cnt_2[self.num2[index]] += 1

    def count(self, tot: int) -> int:
        ans = 0
        for num in self.nums1:
            ans += self.cnt_2[tot - num]
        return ans

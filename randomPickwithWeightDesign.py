import bisect
import random
from typing import List


class Solution:

    def __init__(self, w: List[int]):
        self.prefix = []
        prefix_sum = 0
        for weight in w:
            prefix_sum += weight
            self.prefix.append(prefix_sum)
        self.total = prefix_sum

    def pickIndex(self) -> int:
        r = random.randint(1, self.total)
        idx = bisect.bisect_left(self.prefix, r)
        return idx


# Preprocessing :Time:O(N),Space:O(N)
# Each query:Time:O(LogN),Space:O(1)


sn = Solution([1, 2, 4])
print(sn.pickIndex())
print(sn.pickIndex())
print(sn.pickIndex())
print(sn.pickIndex())
print(sn.pickIndex())

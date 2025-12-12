from collections import Counter
from typing import List




class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cnt = Counter(tasks)
        x = max(cnt.values())
        s = sum(v == x for v in cnt.values())
        print(s)
        return max(len(tasks), (x - 1) * (n + 1) + s)


s = Solution()
print(s.leastInterval(["A", "A", "A", "B", "B", "B"], 3))

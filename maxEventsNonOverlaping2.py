from bisect import bisect_left
from typing import List


class Solution:
    def maxValue(self, events: List[List[int]], k: int) -> int:
        events.sort(key=lambda event: event[1])
        num_events = len(events)
        dp_table = [[0] * (k + 1) for _ in range(num_events + 1)]
        for i, (start_time, _, value) in enumerate(events, 1):

            previous_index = bisect_left(
                events, start_time, hi=i - 1, key=lambda event: event[1]
            )
            for j in range(1, k + 1):
                dp_table[i][j] = max(
                    dp_table[i - 1][j],
                    dp_table[previous_index][j - 1] + value,
                )
        return dp_table[num_events][k]


sn = Solution()
print(sn.maxValue([[1, 2, 4], [3, 4, 3], [2, 3, 1]], 2))
print(sn.maxValue([[1, 2, 4], [3, 4, 3], [2, 3, 10]], 2))

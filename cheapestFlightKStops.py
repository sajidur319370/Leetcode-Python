from cmath import inf
from typing import List


class Solution:
    def findCheapestPrice(
        self, n: int, flights: List[List[int]], src: int, dst: int, k: int
    ) -> int:
        price = [float(inf)] * n
        price[src] = 0
        for _ in range(k + 1):
            temp = price.copy()
            for s, d, p in flights:
                price[d] = min(price[d], temp[s] + p)
        return -1 if price[dst] == float(inf) else price[dst]


s = Solution()
print(
    s.findCheapestPrice(
        4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1
    )
)
print(
    s.findCheapestPrice(
        4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 2
    )
)

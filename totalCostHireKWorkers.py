import heapq
from typing import List


class Solution:
    def totalCost(self, costs: List[int], k: int, candidates: int) -> int:
        i = 0
        j = len(costs) - 1
        left_heap = []
        right_heap = []
        while i < candidates and i <= j:
            heapq.heappush(left_heap, (costs[i], i))
            i += 1
        while j >= len(costs) - candidates and j >= i:
            heapq.heappush(right_heap, (costs[j], j))
            j -= 1
        res = 0
        for _ in range(k):
            if right_heap and (
                    not left_heap
                    or right_heap[0][0] < left_heap[0][0]
                    or (right_heap[0][0] == left_heap[0][0]
                        and right_heap[0][1] < left_heap[0][1]
                    )
            ):
                cost_idx, idx = heapq.heappop(right_heap)
                res += cost_idx
                if j >= i:
                    heapq.heappush(right_heap, (costs[j], j))
                    j -= 1
            else:
                cost_idx, idx = heapq.heappop(left_heap)
                res += cost_idx
                if i <= j:
                    heapq.heappush(left_heap, (costs[i], i))
                    i += 1
        return res


# Time: O((C+K)*logC)
# Space:O(C)


sn = Solution()
print(sn.totalCost(costs=[17, 12, 10, 2, 7, 2, 11, 20, 8], k=3, candidates=4))
print(sn.totalCost(costs=[1, 2, 4, 1], k=3, candidates=3))

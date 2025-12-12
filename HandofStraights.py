import heapq
from typing import List


class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False
        hand_count_map = {}
        for n in hand:
            hand_count_map[n] = 1 + hand_count_map.get(n, 0)
        minHeap = list(hand_count_map.keys())
        heapq.heapify(minHeap)
        while minHeap:
            minVal = minHeap[0]

            for val in range(minVal, minVal + groupSize):
                if val not in hand_count_map:
                    return False
                hand_count_map[val] -= 1
                if hand_count_map[val] == 0:
                    if val != minHeap[0]:
                        return False
                    heapq.heappop(minHeap)
            return True


# Time Complexity = O(N log N)
# Space Complexity = O(N)

sn = Solution()
print(sn.isNStraightHand(hand=[1, 2, 3, 6, 2, 3, 4, 7, 8], groupSize=3))
print(sn.isNStraightHand(hand=[1, 2, 3, 4, 5], groupSize=4))

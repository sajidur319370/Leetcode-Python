from typing import List


class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        goodTriplet = set()
        for t in triplets:
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue
            for index, value in enumerate(t):
                if value == target[index]:
                    goodTriplet.add(index)

        return len(goodTriplet) == 3


# Time: O(N)
# Space: O(1)


sn = Solution()
print(sn.mergeTriplets(triplets=[[2, 5, 3], [1, 8, 4], [1, 7, 5]], target=[2, 7, 5]))
print(sn.mergeTriplets(triplets=[[2, 5, 3], [2, 3, 4], [1, 2, 5], [5, 2, 3]], target=[5, 5, 5]))

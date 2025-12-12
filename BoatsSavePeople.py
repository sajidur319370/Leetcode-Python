from typing import List


class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        res = 0
        l = 0
        r = len(people) - 1
        while l <= r:
            if people[l] + people[r] <= limit:
                res += 1
                l += 1
                r -= 1
            else:
                res += 1
                r -= 1
        return res


# Time:  O(n log n)
# Space: O(1)

sn = Solution()
print(sn.numRescueBoats(people=[1, 2], limit=3))
print(sn.numRescueBoats(people=[3, 2, 2, 1], limit=3))

from typing import List


class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        potions.sort()
        res = []
        for s in spells:
            idx = len(potions)
            l = 0
            r = len(potions) - 1
            while l <= r:
                mid = l + ((r - l) // 2)
                if potions[mid] * s >= success:
                    r = mid - 1
                    idx = mid
                else:
                    l = mid + 1
            res.append(len(potions) - idx)
        return res


# Time: O((M+N)*logM))
# Space: O(M)

sn = Solution()
print(sn.successfulPairs(spells=[5, 1, 3], potions=[1, 2, 3, 4, 5], success=7))
print(sn.successfulPairs(spells=[3, 1, 2], potions=[8, 5, 8], success=16))

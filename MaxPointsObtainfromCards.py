from typing import List


class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        l = 0
        r = len(cardPoints) - k
        total = sum(cardPoints[r:])
        res = total

        while r < len(cardPoints):
            total += (cardPoints[l] - cardPoints[r])
            res = max(res, total)
            l += 1
            r += 1
        return res


# Time:O(N)
# Space:O(1)

sn = Solution()
print(sn.maxScore(cardPoints=[1, 2, 3, 4, 5, 6, 1], k=3))

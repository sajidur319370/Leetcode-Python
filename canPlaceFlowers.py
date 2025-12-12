from typing import List


class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        flowerbed = [0] + flowerbed + [0]
        l = len(flowerbed)
        cnt = 0
        for i in range(1, l - 1):
            if not flowerbed[i - 1] and not flowerbed[i] and not flowerbed[i + 1]:
                flowerbed[i] = 1
                cnt += 1

        return cnt >= n


sn = Solution()
print(sn.canPlaceFlowers([1, 0, 0, 0, 1], 1))
print(sn.canPlaceFlowers([1, 0, 0, 0, 1], 2))
print(sn.canPlaceFlowers([0, 0, 0, 0, 0], 2))

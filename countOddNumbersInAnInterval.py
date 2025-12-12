class Solution:
    def countOdds(self, low: int, high: int) -> int:

        if low % 2 == 0 and high % 2 == 0:
            return (high - low) // 2
        else:
            return (high - low) // 2 + 1


sn = Solution()
print(sn.countOdds(3, 11))
print(sn.countOdds(3, 12))
print(sn.countOdds(4, 11))
print(sn.countOdds(6, 8))

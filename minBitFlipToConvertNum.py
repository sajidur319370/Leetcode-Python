class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        return (goal ^ start).bit_count()


sn = Solution()
print(sn.minBitFlips(3, 4))
print(sn.minBitFlips(10, 7))

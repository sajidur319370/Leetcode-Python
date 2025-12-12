class Solution:
    def guess(self, num: int, pick: int) -> int:
        if num > pick:
            return -1
        elif num < pick:
            return 1
        else:
            return 0

    def guessNumber(self, n: int, pick: int) -> int:
        low = 0
        high = n
        while low <= high:
            mid = low + (high - low) // 2
            if self.guess(mid, pick) == -1:
                high = mid - 1
            elif self.guess(mid, pick) == 1:
                low = mid + 1
            else:
                return mid
        return -1


sn = Solution()
print(sn.guessNumber(10, 6))

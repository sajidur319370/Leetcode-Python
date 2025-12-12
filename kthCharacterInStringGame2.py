from typing import List


class Solution:
    def kthCharacter(self, k: int, operations: List[int]) -> str:
        k -= 1
        num = k
        bits = 0
        while num:
            num //= 2
            bits += 1
        ans = 0
        for i in range(bits):
            if (k >> i) & 1:
                ans += operations[i]
        return chr(ord("a") + (ans % 26))


sn = Solution()
print(sn.kthCharacter(10, [0, 1, 0, 1]))

from typing import List


class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n = len(code)
        res = [0] * n
        if k > 0:
            for i in range(n):
                total = 0
                for j in range(i + 1, i + k + 1):
                    if j < n:
                        total += code[j]
                    else:
                        total += code[j % n]
                res[i] = total
        if k < 0:
            for i in range(n):
                total = 0
                for j in range(i - 1, i + k - 1, -1):
                    if j < 0:
                        total += code[j + n]
                    else:
                        total += code[j]
                res[i] = total

        return res


sn = Solution()
print(sn.decrypt([5, 7, 1, 4], 3))
print(sn.decrypt([1, 2, 3, 4], 0))
print(sn.decrypt([2, 4, 9, 3], -2))

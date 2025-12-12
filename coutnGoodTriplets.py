from typing import List


class Solution:
    def countGoodTriplets(self, arr: List[int], a: int, b: int, c: int) -> int:
        n = len(arr)
        cnt = 0
        for j in range(1, n - 1):
            for i in range(j):
                if abs(arr[i] - arr[j]) <= a:
                    for k in range(j + 1, n):
                        if abs(arr[j] - arr[k]) <= b:
                            if abs(arr[i] - arr[k]) <= c:
                                cnt += 1
        return cnt


sn = Solution()
print(sn.countGoodTriplets([3, 0, 1, 1, 9, 7], 7, 2, 3))
print(sn.countGoodTriplets([1, 1, 2, 2, 3], 0, 0, 1))

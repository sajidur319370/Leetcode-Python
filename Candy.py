from typing import List


class Solution:
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)
        candy_arr = [1] * n
        for i in range(1, n):
            if ratings[i - 1] < ratings[i]:
                candy_arr[i] = candy_arr[i - 1] + 1
        for i in range(n - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                candy_arr[i] = max(candy_arr[i], candy_arr[i + 1] + 1)

        return sum(candy_arr)


sn = Solution()
print(sn.candy([1, 0, 2]))
print(sn.candy([1, 2, 2]))

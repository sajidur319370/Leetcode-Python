from typing import List, Counter


class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        cnt = Counter(nums)
        m = max(cnt.values())
        sort_cnt = dict(sorted(cnt.items(), key=lambda x: x[1]))
        res = []
        for i in range(1, m + 1):
            same_freq = []
            for key, values in sort_cnt.items():
                if values == i:
                    same_freq.extend([key] * values)
            same_freq.sort(reverse=True)
            res += same_freq
        return res


sn = Solution()
print(sn.frequencySort([-1, 1, -6, 4, 5, -6, 1, 4, 1]))

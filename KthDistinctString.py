from typing import List, Counter


class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        cnt = Counter(arr)
        i = 0
        for key, val in cnt.items():
            if val == 1:
                if i == k - 1:
                    return key
                i += 1
        return ""


sn = Solution()
print(sn.kthDistinct(["d", "b", "c", "b", "c", "a"], 2))

from typing import List, Counter


class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        cnt = Counter(arr)
        unique = []
        for key, val in cnt.items():
            if val in unique:
                return False
            else:
                unique.append(val)
        return True


sn = Solution()
print(sn.uniqueOccurrences([1, 2, 2, 1, 1, 3]))
print(sn.uniqueOccurrences([1, 2]))
print(sn.uniqueOccurrences([-3, 0, 1, -3, 1, 1, 1, -3, 10, 0]))

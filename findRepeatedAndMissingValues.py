from typing import List


class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        dim = len(grid)
        n = dim * dim
        all_elem = [num for row in grid for num in row]
        existing_total = sum(all_elem)
        distinct_elem = set(all_elem)
        real_total = sum(distinct_elem)
        expected_total = n * (n + 1) / 2
        duplicate = int(existing_total - real_total)
        missing = int(expected_total - real_total)

        return [duplicate, missing]


sn = Solution()
print(sn.findMissingAndRepeatedValues([[1, 3], [2, 2]]))
print(sn.findMissingAndRepeatedValues([[9, 1, 7], [8, 9, 2], [3, 4, 6]]))

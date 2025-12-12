from typing import List


class Solution:
    def findMatrix(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
        for num in nums:
            for row in res:
                if num not in row:
                    row.append(num)
                    break
                else:
                    if [] in res:
                        continue
                    else:
                        res.append([])
        while [] in res:
            res.remove([])
        return res


sn = Solution()
print(sn.findMatrix([1, 3, 4, 1, 2, 3, 1]))
print(sn.findMatrix([1, 3, 4, 2]))
print(sn.findMatrix([9, 8, 8, 4, 9, 8, 8, 3, ]))

from typing import List


class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        triangle = [[1]]
        for i in range(rowIndex):
            temp = [0] + triangle[-1] + [0]
            row = []
            for j in range(len(triangle[-1]) + 1):
                row.append(temp[j] + temp[j + 1])
            triangle.append(row)
        return triangle[-1]


sn = Solution()
print(sn.getRow(3))
print(sn.getRow(5))

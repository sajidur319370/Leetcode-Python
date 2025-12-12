from typing import List


class Solution:

    def minOperations(self, logs: List[str]) -> int:
        folder = []
        for op in logs:
            if op == "./":
                continue
            elif op == "../":
                folder.pop()
            else:
                folder.append(op)
        return len(folder)


sn = Solution()
print(sn.minOperations(["d1/", "d2/", "../", "d21/", "./"]))
print(sn.minOperations(["d1/", "d2/", "./", "d3/", "../", "d31/"]))

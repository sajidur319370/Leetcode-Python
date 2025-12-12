from typing import List


class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        strSet = {s for s in nums}

        def backtrack(i, cur):
            if i == len(nums):
                res = "".join(cur)
                if res not in strSet:
                    return res
                else:
                    return None

            res = backtrack(i + 1, cur)
            if res:
                return res
            cur[i] = "1"
            res = backtrack(i + 1, cur)
            if res:
                return res
            return None

        return backtrack(0, ["0" for s in nums])


# Time: O(N⋅2^N)
# Space:O(N^2)

sn = Solution()
print(sn.findDifferentBinaryString(nums=["01", "10"]))
print(sn.findDifferentBinaryString(nums=["111", "011", "001"]))

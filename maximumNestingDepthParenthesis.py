class Solution:
    def maxDepth(self, s: str) -> int:
        count = 0
        ans = 0
        for c in s:
            if c == "(":
                count += 1
                ans = max(count, ans)
            if c == ")":
                count -= 1
        return ans


sn = Solution()
print(sn.maxDepth("(1+(2*3)+((8)/4))+1"))
print(sn.maxDepth("(1)+((2))+(((3)))"))

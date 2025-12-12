class Solution:
    def removeStars(self, s: str) -> str:
        stk = []
        s_arr = list(s)
        for c in s_arr:
            if stk and c == "*":
                stk.pop()
            else:
                stk.append(c)
        return "".join(stk)


sn = Solution()
print(sn.removeStars("leet**code**"))

class Solution:
    def clearDigits(self, s: str) -> str:
        stk = []
        for c in s:
            if not stk:
                stk.append(c)
            else:
                if 97 <= ord(stk[-1]) <= 122 and 48 <= ord(c) <= 57:
                    stk.pop()
                else:
                    stk.append(c)
        return "".join(stk)


sn = Solution()
print(sn.clearDigits("abc"))
print(sn.clearDigits("abc"))
print(sn.clearDigits("abc52b7b3b"))

class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stk_s = []
        stk_t = []
        for c in s:
            if c == "#" and not stk_s:
                continue
            elif c == "#" and stk_s:
                stk_s.pop()
            else:
                stk_s.append(c)

        for d in t:
            if d == "#" and not stk_t:
                continue
            elif d == "#" and stk_t:
                stk_t.pop()
            else:
                stk_t.append(d)

        return stk_s == stk_t


sn = Solution()
print(sn.backspaceCompare("abc##", "ac#d#"))
print(sn.backspaceCompare("##bc##", "c#d#"))
print(sn.backspaceCompare("##", "#c#d######"))

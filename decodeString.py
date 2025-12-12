from collections import deque


class Solution:
    def decodeString(self, s: str) -> str:
        stk = []
        stk_num = []
        r = ""
        for c in s:
            if c in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']:
                r += c
            elif c == "[":
                stk_num.append(r)
                stk.append(c)
                r = ""
            elif c == "]":
                temp = deque()
                while stk[-1] != "[":
                    temp.appendleft(stk.pop())
                stk.pop()
                stk.extend(temp * int(stk_num.pop()))
            else:
                stk.append(c)
        return "".join(stk)


sn = Solution()
print(sn.decodeString("3[a]2[bc]"))
print(sn.decodeString("3[a2[c]]"))
print(sn.decodeString("3[a2[c3[d4[f]]]]"))
print(sn.decodeString("300[a]11[b]"))

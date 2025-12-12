class Solution:
    def longestValidParentheses(self, s: str) -> int:
        if not s:
            return 0
        stack, res = [-1], 0
        for i, ch in enumerate(s):
            if ch == "(":
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    res = max(res, i - stack[-1])
        return res


# Time:O(N)
# Space:O(1)
sn = Solution()
print(sn.longestValidParentheses(")))(())((("))
print(sn.longestValidParentheses("(())((("))
print(sn.longestValidParentheses(")))(())"))
print(sn.longestValidParentheses("()(())()"))

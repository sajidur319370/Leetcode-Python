class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []

        for digit in num:
            while stack and k > 0 and stack[-1] > digit:
                stack.pop()
                k -= 1
            stack.append(digit)

        while k > 0:
            stack.pop()
            k -= 1

        # lstrip('0')
        # Return a copy of the string
        # with leading whitespace removed.
        result = ''.join(stack).lstrip('0')

        return result if result else "0"


# Time: O(n)
# Space: O(n)

sn = Solution()
print(sn.removeKdigits(num="1432219", k=3))
print(sn.removeKdigits(num="10200", k=1))

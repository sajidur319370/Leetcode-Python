class Solution:
    def toLowerCase(self, s: str) -> str:
        result = []
        for ch in s:
            ascii_val = ord(ch)  # get ASCII value
            if 65 <= ascii_val <= 90:  # 'A' to 'Z'
                result.append(chr(ascii_val + 32))
            else:
                result.append(ch)
        return "".join(result)


# Time:O(N)
# Space:O(N)

sn = Solution()
print(sn.toLowerCase("HELLO"))

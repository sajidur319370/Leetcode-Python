class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        largest = 0
        for i in range(len(s)):
            for j in range(i + 1, len(s)):
                if s[i] == s[j]:
                    largest = max(largest, j - i - 1)
        return largest


sn = Solution()
print(sn.maxLengthBetweenEqualCharacters("abcdafghiglmnfljkjkf"))
print(sn.maxLengthBetweenEqualCharacters("abcdafghiglmnfrereref"))

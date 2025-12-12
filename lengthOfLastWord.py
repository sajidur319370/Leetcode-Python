class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        return len(s.split()[-1])


sn = Solution()
print(sn.lengthOfLastWord("Hello World"))

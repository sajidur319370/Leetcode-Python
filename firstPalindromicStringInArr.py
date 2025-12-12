from typing import List


class Solution:
    def firstPalindrome(self, words: List[str]) -> str:
        for w in words:
            if w == w[::-1]:
                return w
        return ""


sn = Solution()
print(sn.firstPalindrome(["abc", "car", "ada", "racecar", "cool"]))
print(sn.firstPalindrome(["notapalindrome", "racecar"]))
print(sn.firstPalindrome(["def", "ghi"]))

from collections import Counter


class Solution:
    def firstUniqChar(self, s: str) -> int:
        char_count = Counter(s)
        target = ''
        for key in char_count:
            if char_count[key] == 1:
                target = key
                break
        for i in range(len(s)):
            if s[i] == target:
                return i
        return -1


sn = Solution()
print(sn.firstUniqChar("loveleetcode"))
print(sn.firstUniqChar("leetcode"))

from typing import List


class Solution:
    def isPrefix(self, word, prefix) -> bool:
        n = len(prefix)
        m = len(word)
        if n > m:
            return False
        elif word[:n] == prefix:
            return True
        else:
            return False

    def prefixCount(self, words: List[str], pref: str) -> int:
        cnt = 0
        for w in words:
            if self.isPrefix(w, pref):
                cnt += 1
        return cnt


sn = Solution()
print(sn.prefixCount(["pay", "attention", "practice", "attend"], "at"))
print(sn.prefixCount(["leetcode", "win", "loops", "success"], "code"))

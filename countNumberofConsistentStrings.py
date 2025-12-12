from typing import List


class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        occur = 0
        for w in words:
            for c in allowed:
                w = w.replace(c, "")
            if len(w) == 0:
                occur += 1

        return occur


sn = Solution()
print(sn.countConsistentStrings("ab", ["ad", "bd", "aaab", "baa", "badab"]))
print(sn.countConsistentStrings("abc", ["a", "b", "c", "ab", "ac", "bc", "abc"]))
print(sn.countConsistentStrings("cad", ["cc", "acd", "b", "ba", "bac", "bad", "ac", "d"]))

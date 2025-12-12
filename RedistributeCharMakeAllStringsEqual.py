from typing import List


class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        char_count = {}
        for w in words:
            for c in w:
                if c not in char_count:
                    char_count[c] = 1
                else:
                    char_count[c] += 1
        n = len(words)
        for c in char_count:
            if char_count[c] % n:
                return False
        return True


sn = Solution()
print(sn.makeEqual(["abc", "aabc", "bc"]))
print(sn.makeEqual(["a", "a", "a"]))
print(sn.makeEqual(["a", "b", "a"]))
print(sn.makeEqual(["abc", "bac"]))

from collections import Counter


class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if len(word1) != len(word2):
            return False
        c1 = Counter(word1)
        c2 = Counter(word2)
        if set(c1.keys()) != set(c2.keys()):
            return False
        if sorted(c1.values()) != sorted(c2.values()):
            return False
        return True


# Time: O(n)
# Space: O(1)

sn = Solution()
print(sn.closeStrings(word1="abc", word2="bca"))
print(sn.closeStrings(word1="a", word2="aa"))
print(sn.closeStrings(word1="cabbba", word2="abbccc"))

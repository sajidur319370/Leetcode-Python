from typing import List


class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        str1 = "".join(word1)
        str2 = "".join(word2)
        return str1 == str2


sn = Solution()
print(sn.arrayStringsAreEqual(["ab", "c"], ["a", "bc"]))
print(sn.arrayStringsAreEqual(["a", "cb"], ["ab", "c"]))

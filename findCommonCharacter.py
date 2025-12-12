from collections import Counter
from typing import List


class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        result = Counter(words[0])
        for w in words:
            result = result & Counter(w)
        return list(result.elements())


sn = Solution()
print(sn.commonChars(["bella", "label", "roller"]))

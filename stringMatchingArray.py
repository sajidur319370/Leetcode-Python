from typing import List


class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        substring = []
        for w in words:
            l = len(w)
            for i in range(l):
                for j in range(i + 1, l + 1):
                    if w[i:j] == w:
                        continue
                    substring.append(w[i:j])
        res = []
        for w in words:
            if w in substring:
                res.append(w)
        return res


sn = Solution()
print(sn.stringMatching(["leetcode", "et", "code"]))
print(sn.stringMatching(["mass", "as", "hero", "superhero"]))

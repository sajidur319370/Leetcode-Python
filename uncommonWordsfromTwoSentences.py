from typing import List, Counter


class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        arr1 = s1.split()
        arr2 = s2.split()
        universal = set(arr1).union(set(arr2))
        cnt1 = Counter(arr1)
        cnt2 = Counter(arr2)
        res = []
        for w in universal:
            if (
                    w in cnt1
                    and w in cnt2
                    and cnt1[w] == 1
                    and cnt2[w] == 1
                    or cnt1[w] > 1
                    or cnt2[w] > 1
            ):
                continue
            else:
                res.append(w)
        return res


sn = Solution()
print(sn.uncommonFromSentences("I like banana", "I like apple apple"))
print(sn.uncommonFromSentences("I like banana banana", "I like apple"))

from collections import defaultdict
from typing import List


class Solution:
    def distinctNames(self, ideas: List[str]) -> int:
        d = defaultdict(set)
        for name in ideas:
            d[name[0]].add(name[1:])
        res = 0
        for prefix1 in d:
            for prefix2 in d:
                if prefix1 != prefix2:
                    common = 0
                    for suffix in d[prefix1]:
                        if suffix in d[prefix2]:
                            common += 1
                    distinct1 = len(d[prefix1]) - common
                    distinct2 = len(d[prefix2]) - common
                    res += distinct1 * distinct2
        return res


sn = Solution()
print(sn.distinctNames(["coffee", "donuts", "time", "toffee"]))

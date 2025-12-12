from typing import List


class Solution:
    def countSeniors(self, details: List[str]) -> int:
        cnt = 0
        for d in details:
            if int(d[11:13]) >= 60:
                cnt += 1
        return cnt


sn = Solution()
print(sn.countSeniors(["7868190130M7522", "5303914400F9211", "9273338290F4010"]))

from typing import List


class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        if len(s) > 12:
            return []
        res = []

        def backtrack(i, dots, current_ip):
            if dots == 4 and i == len(s):
                res.append(current_ip[:-1])
            if dots > 4:
                return
            for j in range(i, min(i + 3, len(s))):
                if s[i] == "0" and j > i:
                    continue
                if int(s[i:j + 1]) <= 255:
                    backtrack(j + 1, dots + 1, current_ip + s[i:j + 1] + ".")
            return

        backtrack(0, 0, "")
        return res


# Time:O(1)
# Space:O(1)

sn = Solution()
print(sn.restoreIpAddresses(s="25525511135"))
print(sn.restoreIpAddresses(s="101023"))

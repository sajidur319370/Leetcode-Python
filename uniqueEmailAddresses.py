from typing import List


class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        unique_email = set()
        for e in emails:
            local, domain = e.split("@")
            local = local.split("+")[0]
            local = local.replace(".", "")
            unique_email.add((local, domain))
        return len(unique_email)


# Time: O(n * m)
# Space: O(n)
sn = Solution()
print(sn.numUniqueEmails(
    emails=["test.email+alex@leetcode.com", "test.e.mail+bob.cathy@leetcode.com", "testemail+david@lee.tcode.com"]))

from collections import defaultdict
from typing import List


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        graph = defaultdict(set)
        email_to_name = {}
        for account in accounts:
            name = account[0]
            for email in account[1:]:
                graph[email].add(account[1])
                graph[account[1]].add(email)
                email_to_name[email] = name

        res = []
        visit = set()
        for email in graph:
            if email not in visit:
                visit.add(email)
                stk = [email]
                local_res = []
                while stk:
                    node = stk.pop()
                    local_res.append(node)
                    for nei in graph[node]:
                        if nei not in visit:
                            stk.append(nei)
                            visit.add(nei)
                res.append([email_to_name[email]] + sorted(local_res))

        return res


# N:Number of Accounts,
# E:Number of Emails per account
# Time:O(N*E*NlogE)
# Space:O(N*E)


sn = Solution()
print(sn.accountsMerge(accounts=[["John", "johnsmith@mail.com", "john_newyork@mail.com"],
                                 ["John", "john00@mail.com", "johnsmith@mail.com"], ["Mary", "mary@mail.com"],
                                 ["John", "johnnybravo@mail.com"]]))

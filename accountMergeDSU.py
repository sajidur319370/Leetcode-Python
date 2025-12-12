from collections import defaultdict
from typing import List


class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.size = [1] * n

    def find(self, p):
        while p != self.parent[p]:
            self.parent[p] = self.parent[self.parent[p]]
            p = self.parent[p]
        return p

    def union(self, x, y):
        px = self.find(x)
        py = self.find(y)
        if px == py:
            return False
        if self.size[px] > self.size[py]:
            self.parent[py] = px
            self.size[px] += self.size[py]
        else:
            self.parent[px] = py
            self.size[py] += self.size[px]
        return True


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = UnionFind(len(accounts))
        email_to_account = {}
        for idx, account in enumerate(accounts):
            for email in account[1:]:
                if email not in email_to_account:
                    email_to_account[email] = idx
                else:
                    uf.union(idx, email_to_account[email])
        account_to_email = defaultdict(list)
        for email, idx in email_to_account.items():
            leader = uf.find(idx)
            account_to_email[leader].append(email)
        res = []
        for idx, emails in account_to_email.items():
            name = accounts[idx][0]
            res.append([name] + sorted(emails))
        return res


# Time Complexity: O(N log N)
# Space Complexity: O(N)
# N = number of accounts,
# E = Number of emails.

sn = Solution()
print(sn.accountsMerge(
    [["John", "johnsmith@mail.com", "john_newyork@mail.com"], ["John", "johnsmith@mail.com", "john00@mail.com"],
     ["Mary", "mary@mail.com"], ["John", "johnnybravo@mail.com"]]))
print(sn.accountsMerge(
    [["Gabe", "Gabe0@m.co", "Gabe3@m.co", "Gabe1@m.co"], ["Kevin", "Kevin3@m.co", "Kevin5@m.co", "Kevin0@m.co"],
     ["Ethan", "Ethan5@m.co", "Ethan4@m.co", "Ethan0@m.co"], ["Hanzo", "Hanzo3@m.co", "Hanzo1@m.co", "Hanzo0@m.co"],
     ["Fern", "Fern5@m.co", "Fern1@m.co", "Fern0@m.co"]]))

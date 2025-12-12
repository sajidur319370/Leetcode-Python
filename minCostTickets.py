from typing import List


class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
       dp = {}
       n = len(days)
       def dfs(i):
           if i == n:
               return 0
           if i in dp:
               return dp[i]
           dp[i] = float('inf')
           for day, cost in zip([1,7,30],costs):
               j=i
               while j< n and days[j] < days[i]+day:
                   j+=1
               dp[i] = min(dp[i],cost+dfs(j))
           return dp[i]
       return dfs(0)
s = Solution()
print(s.mincostTickets([1,2,4,6,8,30],[2,7,15]))
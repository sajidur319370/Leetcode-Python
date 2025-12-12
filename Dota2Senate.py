from collections import deque


class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        q = deque(list(senate))
        while len(q) > 1:
            party = q.popleft()
            if party == "R":
                if "D" in q:
                    q.remove("D")
                    q.append("R")
            else:
                if "R" in q:
                    q.remove("R")
                    q.append("D")

        print(q)

        return 'Radiant' if q[0] == 'R' else "Dire"


sn = Solution()
print(sn.predictPartyVictory('RDDR'))

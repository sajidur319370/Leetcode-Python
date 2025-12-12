class Solution:
    def minLength(self, s: str) -> int:
        res = []
        for c in s:
            if res:
                if res[-1] == "A" and c == "B":
                    res.pop()
                elif res[-1] == "C" and c == "D":
                    res.pop()
                else:
                    res.append(c)
            else:
                res.append(c)
        return len(res)


sn = Solution()
print(sn.minLength("ABFCACDB"))

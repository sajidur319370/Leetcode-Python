class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        sum_s, sum_t = 0, 0
        for c in t:
            sum_s += ord(c)
        for c in s:
            sum_t += ord(c)

        diff = sum_s - sum_t
        return str(chr(diff))


sn = Solution()
print(sn.findTheDifference("karim", "kimran"))

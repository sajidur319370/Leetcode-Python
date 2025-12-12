class Solution:
    def maxScore(self, s: str) -> int:
        score = 0
        for i in range(1, len(s)):
            left = s[:i]
            right = s[i:]
            zero_cnt = 0
            one_cnt = 0
            for z in left:
                if z == "0":
                    zero_cnt += 1
            for o in right:
                if o == "1":
                    one_cnt += 1
            score = max(score, zero_cnt + one_cnt)

        return score


sn = Solution()
print(sn.maxScore("011101"))
print(sn.maxScore("1111"))

class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        s = 'L' + dominoes + 'R'
        res = list(s)
        n = len(s)

        i = 0
        for j in range(1, n):
            if s[j] != '.':
                if j - i > 1:
                    left, right = s[i], s[j]
                    if left == right:
                        for k in range(i + 1, j):
                            res[k] = left
                    elif left == 'R' and right == 'L':
                        l, r = i + 1, j - 1
                        while l < r:
                            res[l] = 'R'
                            res[r] = 'L'
                            l += 1
                            r -= 1
                i = j

        return ''.join(res)[1:-1]


# Time:	O(n)
# Space:O(n)

sn = Solution()
print(sn.pushDominoes("RR.L"))
print(sn.pushDominoes(".L.R...LR..L.."))

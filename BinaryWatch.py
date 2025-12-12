class Solution:
    def readBinaryWatch(self, num):
        res = []

        def backtrack(i, cnt, h, m):
            if h > 11 or m > 59:
                return

            if cnt == num:
                res.append("{}:{:02d}".format(h, m))
                return

            if i == 10:
                return

            # LED ON
            if i < 4:  # hour LED
                backtrack(i + 1, cnt + 1, h | (1 << i), m)
            else:  # minute LED
                backtrack(i + 1, cnt + 1, h, m | (1 << (i - 4)))
            # LED OFF
            backtrack(i + 1, cnt, h, m)  # skip current LED

        backtrack(0, 0, 0, 0)
        return res


# Time: O(C(10, num))
# Space: O(10)

sn = Solution()
print(sn.readBinaryWatch(0))
print(sn.readBinaryWatch(1))
print(sn.readBinaryWatch(2))

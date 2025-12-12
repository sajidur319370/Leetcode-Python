class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        rows = [[] for _ in range(numRows)]
        i = 0
        d = 1
        for c in s:
            rows[i].append(c)
            if i == 0:
                d = 1
            elif i == numRows - 1:
                d = -1
            i += d
        convert = ""
        for i in range(numRows):
            convert += "".join(rows[i])
        return convert


# TIME:O(N*numRows)
sn = Solution()
print(sn.convert("PAYPALISHARING", 3))

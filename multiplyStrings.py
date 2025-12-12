class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        m, n = len(num1), len(num2)
        res = [0] * (m + n)
        num1, num2 = num1[::-1], num2[::-1]
        for i in range(m):
            for j in range(n):
                digit = int(num1[i]) * int(num2[j])
                res[i + j] += digit
                res[i + j + 1] += res[i + j] // 10  # carry
                res[i + j] %= 10
        # remove leading zeros i.e "30" * "30"
        while len(res) > 1 and res[-1] == 0:
            res.pop()
        return ''.join(map(str, res[::-1]))


# Time: O(m * n)
# Space: O(m + n)

sn = Solution()
print(sn.multiply(num1="2", num2="3"))
print(sn.multiply(num1="123", num2="456"))

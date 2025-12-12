class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        A = len(word1)
        B = len(word2)
        a = 0
        b = 0
        W = 1
        res = []
        while a < A and b < B:
            if W == 1:
                res.append(word1[a])
                a += 1
                W += 1
            else:
                res.append(word2[b])
                b += 1
                W -= 1
        while a < A:
            res.append(word1[a])
            a += 1
        while b < B:
            res.append(word2[b])
            b += 1

        return "".join(res)

    # Time:O(n=A+B)
    # Space:O(n=A+B)


s = Solution()
print(s.mergeAlternately("abc", "pqrst"))
print(s.mergeAlternately("abcde", "pq"))

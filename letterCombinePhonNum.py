from typing import List


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits == "":
            return []

        letters_map = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        sol = []
        ans = []
        n = len(digits)

        def backtrack(i):
            if i == n:
                ans.append("".join(sol))
                return
            for letter in letters_map[digits[i]]:
                sol.append(letter)
                backtrack(i + 1)
                sol.pop()

        backtrack(0)
        return ans


sn = Solution()
print(sn.letterCombinations("45"))

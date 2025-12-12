from typing import List


class Solution:
    def minStickers(self, stickers: List[str], target: str) -> int:
        letterCountAll = []
        for index, word in enumerate(stickers):
            letterCountAll.append({})
            for letter in word:
                letterCountAll[index][letter] = 1 + letterCountAll[index].get(letter, 0)

        dp = {}

        def dfs(targetWord, letterCount):
            if targetWord in dp:
                return dp[targetWord]
            result = 1 if letterCount else 0
            remTarget = ""
            for letter in targetWord:
                if letter in letterCount and letterCount[letter] > 0:
                    letterCount[letter] -= 1
                    print(letterCount)
                else:
                    remTarget += letter

            if remTarget:
                used = float("inf")
                for letterCount in letterCountAll:
                    if remTarget[0] not in letterCount:
                        continue
                    print("=============")
                    print(letterCount)
                    used = min(used, dfs(remTarget, letterCount.copy()))
                dp[remTarget] = used
                result += used
            return result

        answer = dfs(target, {})
        return answer if answer != float("inf") else -1


s = Solution()
print(s.minStickers(["with", "example", "science"], "thehat"))
print(s.minStickers(["with", "example", "science"], "apple"))
print(s.minStickers(["with", "example", "science"], "garbage"))

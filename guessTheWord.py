# Original Version
"""
import random
from typing import List


class Solution:
    def match(self, word1, word2):
        count = 0
        for i in range(6):
            if word1[i] == word2[i]:
                count += 1
        return count

    def findSecretWord(self, words: List[str], master: 'Master') -> None:
        candidates = words[:]
        for _ in range(30):
            guess_word = random.choice(candidates)
            x = master.guess(guess_word)
            if x == 6:
                return
            new_candidates = []
            for w in candidates:
                if self.match(w, guess_word) == x:
                    new_candidates.append(w)
            candidates = new_candidates

# Time Complexity: O(N)
# Space Complexity: O(N)

"""
import random
from typing import List


class Solution:
    def match(self, word1, word2):
        count = 0
        for i in range(6):
            if word1[i] == word2[i]:
                count += 1
        return count

    def guess(self, random_guess: str, fixed_guess: str) -> int:
        return self.match(random_guess, fixed_guess)

    def findSecretWord(self, secret: str, words: List[str]) -> str:
        candidates = words[:]
        for i in range(30):
            print(candidates)
            if not candidates:
                return "No Correct Guess"
            guess_word = random.choice(candidates)
            x = self.guess(guess_word, secret)
            print(x)
            if x == 6:
                return "Correct Guess"
            new_candidates = []
            for w in candidates:
                if self.match(w, guess_word) == x:
                    new_candidates.append(w)
            candidates = new_candidates
        return ""


sn = Solution()
print(sn.findSecretWord(secret="abcczz", words=["acckzz", "ccbazz", "eiowzz", "abcczz"]))
print(sn.findSecretWord(secret="acckzp", words=["acckzz", "ccbazz", "eiowzz", "abcczz"]))
print(sn.findSecretWord(secret="maltoba", words=["acckzz", "ccbazz", "eiowzz", "abcczz", "maltoba"]))

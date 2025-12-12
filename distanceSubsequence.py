class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        # Length of the string 't' to find
        target_length = len(t)
        # Initialize a DP array with zeros and set the first element to 1
        dp = [1] + [0] * target_length

        # Loop through each character in string 's'
        for char in s:
            # Iterate backwards through the target 't'
            for j in range(target_length, 0, -1):
                # When the characters match, update the DP array
                if char == t[j - 1]:
                    dp[j] += dp[j - 1]

        # Return the last element in the DP array, which holds the answer
        return dp[target_length]

sln = Solution()
print(sln.numDistinct("rabbbit","rabit"))
print(sln.numDistinct("rabbbit","rabbit"))
print(sln.numDistinct("rabbbit","rabbbit"))
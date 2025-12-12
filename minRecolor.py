from json.encoder import INFINITY


class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        ans = INFINITY
        for i in range(len(blocks) - k + 1):
            cnt = 0
            for j in range(i, i + k):
                if blocks[j] == "W":
                    cnt += 1
            ans = min(ans, cnt)

        return ans if ans is not INFINITY else 0


sn = Solution()
print(sn.minimumRecolors("WBBWWBBWBW", 7))
print(sn.minimumRecolors("BWWWBB", 6))

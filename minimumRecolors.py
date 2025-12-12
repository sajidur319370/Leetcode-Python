from json.encoder import INFINITY


class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        blocks_bit_string = ""
        for b in blocks:
            blocks_bit_string += "1" if b == "B" else "0"
        black_bit_string = "1" * k
        ans = INFINITY
        for i in range(len(blocks_bit_string) - k + 1):
            decimal_of_binary_changed = (int(blocks_bit_string[i:i + k], 2) ^
                                         int(black_bit_string, 2))
            operations = bin(decimal_of_binary_changed).count('1')
            ans = min(operations, ans)
        return ans


sn = Solution()
print(sn.minimumRecolors("WBBWWBBWBW", 7))
print(sn.minimumRecolors("BWWWBB", 6))

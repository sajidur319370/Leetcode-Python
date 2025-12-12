from typing import List


class Solution:
    def compress(self, chars: List[str]) -> int:
        read_idx = 0
        write_idx = 0
        N = len(chars)
        while read_idx < N:
            end_idx = read_idx + 1
            while end_idx < N and chars[read_idx] == chars[end_idx]:
                end_idx += 1
            chars[write_idx] = chars[read_idx]
            write_idx += 1
            consecutive_count = end_idx - read_idx
            if consecutive_count > 1:
                s = str(consecutive_count)
                for c in s:
                    chars[write_idx] = c
                    write_idx += 1
            read_idx = end_idx
        return write_idx


sn = Solution()
print(sn.compress(["c", "a", "a", "b", "b", "b", "b", "b", "b", "b", "b", "b", "d", "d", "d", "a", "a", ]))

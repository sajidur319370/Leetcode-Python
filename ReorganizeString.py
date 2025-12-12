import heapq
from collections import Counter


class Solution:
    def reorganizeString(self, s: str) -> str:
        char_counts = Counter(s)
        maxHeap = [[-cnt, ch] for ch, cnt in char_counts.items()]
        heapq.heapify(maxHeap)
        res = ''
        prev = None
        while maxHeap or prev:
            if not maxHeap and prev:
                return ''
            cnt, ch = heapq.heappop(maxHeap)
            res = res + ch
            cnt += 1
            if prev:
                heapq.heappush(maxHeap, prev)
                prev = None
            if cnt != 0:
                prev = [cnt, ch]

        return res


# Time Complexity:O(N)
# Space Complexity: O(N)

sn = Solution()
print(sn.reorganizeString(s="aab"))
print(sn.reorganizeString(s="aaab"))

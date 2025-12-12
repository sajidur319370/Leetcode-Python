import heapq


class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        maxHeap = []
        if a:
            heapq.heappush(maxHeap, (-a, "a"))
        if b:
            heapq.heappush(maxHeap, (-b, "b"))
        if c:
            heapq.heappush(maxHeap, (-c, "c"))

        res = ""
        while maxHeap:
            val_once, char_once = heapq.heappop(maxHeap)
            if len(res) > 1 and res[-1] == res[-2] == char_once:
                if not maxHeap:
                    break
                val_again, char_again = heapq.heappop(maxHeap)
                val_again += 1
                res += char_again
                if val_again:
                    heapq.heappush(maxHeap, (val_again, char_again))
            else:
                val_once += 1
                res += char_once
            if val_once:
                heapq.heappush(maxHeap, (val_once, char_once))

        return res


# Time:O(n)
# Space:O(1)

sn = Solution()
print(sn.longestDiverseString(a=1, b=1, c=7))
print(sn.longestDiverseString(a=7, b=1, c=0))

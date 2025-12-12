from typing import List


class Solution:
    def binary_search(self, arr, target):
        l = 0
        r = len(arr) - 1
        while l <= r:
            m = l + (r - l) // 2
            if arr[m] < target:
                l = m + 1
            else:
                r = m - 1
        return l

    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        envelopes.sort(key=lambda x: (x[0], -x[1]))
        height = [h for w, h in envelopes]
        lis = []  # Longest Increasing Subsequence
        for h in height:
            i = self.binary_search(lis, h)
            if len(lis) == i:
                lis.append(h)
            else:
                lis[i] = h
        return len(lis)


# Time:	O(N log N)
# Space: O(N)

sn = Solution()
print(sn.maxEnvelopes(envelopes=[[5, 4], [6, 4], [6, 7], [2, 3]]))
print(sn.maxEnvelopes(envelopes=[[1, 1], [1, 1], [1, 1]]))

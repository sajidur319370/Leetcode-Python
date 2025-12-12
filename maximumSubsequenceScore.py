import heapq


class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        paired = sorted(zip(nums2, nums1), reverse=True)
        heap = []
        sum_heap = 0
        max_score = 0
        for num2, num1 in paired:
            heapq.heappush(heap, num1)
            sum_heap += num1
            if len(heap) > k:
                sum_heap -= heapq.heappop(heap)
            if len(heap) == k:
                max_score = max(max_score, sum_heap * num2)
        return max_score


# Time:O(N*LogN)
# Space:O(K)

sn = Solution()
print(sn.maxScore(nums1=[1, 3, 3, 2], nums2=[2, 1, 3, 4], k=3))
print(sn.maxScore(nums1=[4, 2, 3, 1, 1], nums2=[7, 5, 10, 9, 6], k=1))
print(sn.maxScore(nums1=[2, 1, 14, 12], nums2=[11, 7, 13, 6], k=3))

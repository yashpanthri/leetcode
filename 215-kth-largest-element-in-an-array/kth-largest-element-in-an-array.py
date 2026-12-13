class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        h = [-n for n in nums]
        heapq.heapify(h)
        for i in range(k-1):
            _ = heapq.heappop(h)
        return -h[0]
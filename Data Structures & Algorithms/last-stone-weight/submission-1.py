import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxheap = []
        for i in stones:
            heapq.heappush(maxheap, -i)
        if len(maxheap) == 1:
                return -maxheap[0]
        while maxheap:
            y = heapq.heappop(maxheap)
            x = heapq.heappop(maxheap)
            if x != y:
                heapq.heappush(maxheap, -abs((y - x)))
            if len(maxheap) == 0:
                return 0
            if len(maxheap) == 1:
                return -maxheap[0]
import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = [] # need to add nums into heap
        for n in nums: # add nums into heap here bc init only runs once
            heapq.heappush(self.heap, n)
            if len(self.heap) > self.k:
                heapq.heappop(self.heap)

    def add(self, val: int) -> int: # does not see k or nums
        heapq.heappush(self.heap, val) # push first
        if len(self.heap) > self.k: 
            heapq.heappop(self.heap) # pops off smaller nums & keeps biggest k nums
        return self.heap[0] # smallest in the heap is kth largest

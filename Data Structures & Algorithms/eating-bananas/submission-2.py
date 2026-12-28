class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1 # slowest possible rate
        r = max(piles) # fastest possible rate
        best = r # best rate so far, start with r

        while l <= r:
            k = (l + r) // 2
            time = 0
            for i in piles:
                time += math.ceil(i / k)
            if time <= h:
                best = k
                r = k - 1
            else: # time > h:
                l = k + 1
        
        return best


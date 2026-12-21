class Solution:
    def trap(self, height: List[int]) -> int:
        prefix = [0] * len(height)
        suffix = [0] * len(height)
        
        prefix[0] = height[0]
        for i in range(1, len(height)):
            prefix[i] = max(prefix[i-1], height[i]) # tallest wall left and including i
        
        suffix[len(height) -1] = height[len(height) -1]
        for i in range(len(height) -2, -1, -1):
            suffix[i] = max(suffix[i+1], height[i])

        water_total = 0
        for i in range(len(height) -1):
            water_total += min(prefix[i], suffix[i]) - height[i]
            
        return water_total
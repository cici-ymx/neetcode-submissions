class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [0] * len(nums)
        suffix = [0] * len(nums)
        prefix[0] = 1
        suffix[len(nums) -1] = 1
        for i in range(1,len(nums)):
            # prefix[1] = nums[0]
            # prefix[2] = prefix[1] * nums[1]
            prefix[i] = prefix[i-1] * nums[i-1]
        for i in range(len(nums) -2, -1, -1): 
            # suffix[len(nums) -2] = nums[-1] 
            # suffix[len(nums) -3] = suffix[len(nums) -2] * nums[len(nums) -2]
            suffix[i] = suffix[i+1] * nums[i+1]
        
        result = []
        for i in range(len(nums)):
            result.append(prefix[i] * suffix[i])
        return result


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s = {}

        for i in range(len(nums)):
            d = target - nums[i] # nums[i] is the number at i
            if d in s: # d is a key
                return [s[d], i] # s[d] will be less bc it was added earlier
            s[nums[i]] = i # add the number at i as a key with value i
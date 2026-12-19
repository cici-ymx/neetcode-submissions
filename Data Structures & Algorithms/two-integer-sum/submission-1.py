class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} # key is num, val is index
        for i in range(len(nums)):
            difference = target - nums[i]
            if difference in seen:
                return [seen[difference], i]
            seen[nums[i]] = i # i is the index of difference

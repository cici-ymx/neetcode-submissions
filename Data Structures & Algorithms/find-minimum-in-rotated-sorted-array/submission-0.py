class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1

        while l < r: # stop when one element away
            mid = (l + r) // 2
            if nums[mid] < nums[r]:
                r = mid # min could be mid, so cannot mid - 1
            else: # nums[mid] > nums[r]
                l = mid + 1 # mid is greater already, so min cannot be mid 

        return nums[r]
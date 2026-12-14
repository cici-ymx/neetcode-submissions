class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r: 
            mid = (l + r) // 2
            if nums[mid] > target: # target in bottom half
                r = mid - 1
            elif nums[mid] < target: # target in top half
                l = mid + 1
            else:
                return mid
        return -1
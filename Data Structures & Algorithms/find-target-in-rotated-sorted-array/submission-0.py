class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] >= nums[l]: # left half is sorted
                if nums[l] <= target < nums[mid]: # target is in left half
                    r = mid - 1
                else: #  target is not in left half
                    l = mid + 1
            else: # nums[mid] < nums[r] -> right half is sorted
                if nums[r] >= target > nums[mid]: # target is in right half
                    l = mid + 1
                else: # target is not in right half
                    r = mid - 1
        return -1

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = 0
        fast = 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        slow2 = 0
        while slow2 != fast: 
            fast = nums[fast] # same speed now
            slow2 = nums[slow2]
            
        return slow2 # it ends up at the start of the cycle, not the front of the list, because both pointers are the same number of steps away from it


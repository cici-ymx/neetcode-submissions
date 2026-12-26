class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums_sorted = sorted(nums)
        answer = []

        for i in range(len(nums_sorted) -2): # i is the first of the 3 numbers
            if i > 0 and nums_sorted[i] == nums_sorted[i-1]:
                continue # for skipping an i if the i before was the same
            l = i + 1
            r = len(nums_sorted) -1
            while l < r: 
                total = nums_sorted[i] + nums_sorted[l] + nums_sorted[r] # inside while
                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                else: 
                    answer.append([nums_sorted[i], nums_sorted[l], nums_sorted[r]])
                    l += 1 # still need to move l and r
                    r -= 1
                    while l < r and nums_sorted[r] == nums_sorted[r+1]:
                        r -= 1
                    while l < r and nums_sorted[l] == nums_sorted[l-1]:
                        l += 1
        return answer
        

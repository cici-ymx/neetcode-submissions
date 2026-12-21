class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:  
        nums_sorted = sorted(nums)
        answer = list()
        for i in range(len(nums_sorted) -1):
            if i > 0 and nums_sorted[i] == nums_sorted[i-1]:
                continue
            l = i + 1
            r = len(nums_sorted) - 1
            # -nums[i] = nums[l] + nums[r]
            while l < r:
                if nums_sorted[l] + nums_sorted[r] < -nums_sorted[i]:
                    l += 1
                elif nums_sorted[l] + nums_sorted[r] > -nums_sorted[i]:
                    r -= 1
                else:
                    answer.append([nums_sorted[i], nums_sorted[l], nums_sorted[r]])
                    l += 1
                    r -= 1
                    while l < r and nums_sorted[l] == nums_sorted[l-1]:
                        l += 1
                    while l < r and nums_sorted[r] == nums_sorted[r+1]:
                        r -= 1   
        return answer
        
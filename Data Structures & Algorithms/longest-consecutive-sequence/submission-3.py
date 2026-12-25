class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        max_length = 0
        for n in nums_set:
            if n-1 not in nums_set:
                cur = n
                length = 1
                while cur + 1 in nums_set:
                    cur += 1
                    length += 1
                max_length = max(max_length, length)
        return max_length

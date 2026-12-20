class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        r = 0
        l = len(numbers) -1
        for n in numbers:
            sum = numbers[l] + numbers[r]
            if sum > target:
                l -= 1
            elif sum < target:
                r += 1
            else: 
                return [r+1, l+1]
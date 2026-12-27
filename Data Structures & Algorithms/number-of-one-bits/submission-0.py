class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        while n > 0:
            count += n % 2   # add the last bit (0 or 1)
            n //= 2          # drop the last bit
        return count
        
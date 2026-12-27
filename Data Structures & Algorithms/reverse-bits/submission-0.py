class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0
        for i in range(32):
            result = result * 2 + n % 2   # make room, add n's last bit
            n //= 2                       # drop n's last bit
        return result
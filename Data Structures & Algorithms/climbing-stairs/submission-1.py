class Solution:
    def climbStairs(self, n: int) -> int:
    # the number of wayt to reach top = num of one before + num of one before that
        if n <= 2:
            return n
        dp = [0] * (n + 1)
        dp[1] = 1
        dp[2] = 2
        for i in range(3, n+1):
            dp[i] = dp[i-1] + dp[i-2]
        return dp[n]
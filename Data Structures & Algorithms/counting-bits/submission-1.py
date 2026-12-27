class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = [0] * (n + 1)           # n + 1 slots: 0 through n
        for i in range(1, n + 1):
            ans[i] = ans[i // 2] + i % 2
        return ans
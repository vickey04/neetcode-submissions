# DP - Bottom-Up
class Solution:
    def jump(self, nums: List[int]) -> int:

        n = len(nums)
        dp = [float("Inf")] * n
        dp[n - 1] = 0

        for i in range(n - 2, -1, -1):
            jumps = min(nums[i], n - 1 - i)
            for j in range(1, jumps + 1):
                dp[i] = min(dp[i], 1 + dp[i + j])
        
        return dp[0]
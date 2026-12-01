# DP - Bottom-Up
class Solution:
    def jump(self, nums: List[int]) -> int:

        n = len(nums)
        dp = [float("Inf")] * n
        dp[n - 1] = 0

        for i in range(n - 2, -1, -1):
            end = min(nums[i] + i, n - 1)
            for j in range(i + 1, end + 1):
                dp[i] = min(dp[i], 1 + dp[j])
        
        return dp[0]
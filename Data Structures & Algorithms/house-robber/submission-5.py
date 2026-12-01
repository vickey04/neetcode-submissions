class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        n = len(nums)
        money = [0 for i in range(n + 1)]
        money[n - 1] = nums[n - 1]
        for i in range(n - 2, -1, -1):
            money[i] = max(nums[i] + money[i + 2], money[i + 1])
        
        return money[0]
        
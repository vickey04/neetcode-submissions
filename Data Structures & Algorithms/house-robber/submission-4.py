class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        n = len(nums)
        money = [-1 for i in range(n)]
        money[n - 1] = nums[n - 1] 
        def dfs(i):
            if i >= len(nums):
                return 0
            if money[i] != -1:
                return money[i]
            money[i] = max(nums[i] + dfs(i + 2), dfs(i + 1))
            return money[i]
            
        return dfs(0)
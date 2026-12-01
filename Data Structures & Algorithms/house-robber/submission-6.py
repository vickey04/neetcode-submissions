class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        n = len(nums)
        secondLast = 0
        money = last = nums[n - 1]
        for i in range(n - 2, -1, -1):
            money = max(nums[i] + secondLast, last)
            secondLast = last
            last = money
        
        return money
        
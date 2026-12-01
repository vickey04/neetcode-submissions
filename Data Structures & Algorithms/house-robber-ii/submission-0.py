class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        return max(nums[0], self.linearRob(nums[:-1]), self.linearRob(nums[1:]))    
    

    def linearRob(self, nums):
        if not nums:
            return 0
        
        last = secondLast = 0
        for num in nums:
            money = max(num + secondLast, last)
            secondLast = last
            last = money
        return money
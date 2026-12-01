class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        secondLast = last = 0
        for num in nums:
            money = max(num + secondLast, last)
            secondLast = last
            last = money
        
        return money
        
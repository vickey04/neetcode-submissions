class Solution:
    def climbStairs(self, n: int) -> int:
        prev1 = 1
        prev2 = 0
        ways = 0

        for i in range(n):
            temp = prev1
            ways = prev1 + prev2
            prev1 = ways
            prev2 = temp
        
        return ways
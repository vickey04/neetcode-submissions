# Recursion
class Solution:
    def jump(self, nums: List[int]) -> int:

        n = len(nums)

        def dfs(i):
            if i == n - 1:
                return 0
            
            if nums[i] == 0:
                return float("Inf")

            end = min(i + nums[i], n - 1)
            minJumps = float("Inf")
            for j in range(i + 1, end + 1):
                minJumps = min(minJumps, 1 + dfs(j))

            return minJumps
        
        return dfs(0)
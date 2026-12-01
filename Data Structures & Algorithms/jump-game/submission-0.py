class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        reachable = n - 1
        for i in range(n - 1, -1, -1):
            if nums[i] >= (reachable - i):
                reachable = i
        return reachable == 0
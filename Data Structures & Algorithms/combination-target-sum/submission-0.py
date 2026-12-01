class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def backtrack(idx, total, sub):
            if total == target:
                res.append(sub.copy())
                return
            if idx >= len(nums) or total > target:
                return
            sub.append(nums[idx])
            backtrack(idx, total + nums[idx], sub)
            sub.pop()
            backtrack(idx + 1, total, sub)
             
        backtrack(0, 0, [])
        return res
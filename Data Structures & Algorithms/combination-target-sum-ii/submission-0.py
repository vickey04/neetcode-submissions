class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = set()
        n = len(candidates)
        candidates.sort()

        def dfs(i, target, combination):
            if i >= n:
                return
            if candidates[i] > target:
                return
            
            combination.append(candidates[i])
            if candidates[i] == target:
                res.add(tuple(combination))
                combination.pop()
                return
            
            # Include current candidate
            dfs(i + 1, target - candidates[i], combination)

            # Exclude current candidate
            combination.pop()
            while i + 1 < n and candidates[i] == candidates[i + 1]:
                i += 1

            dfs(i + 1, target, combination)

        for i in range(n):
            dfs(0, target, [])

        return [ list(combination) for combination in res ]
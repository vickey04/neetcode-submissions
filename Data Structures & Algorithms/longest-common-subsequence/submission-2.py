# DFS with memoization
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        n1 = len(text1)
        n2 = len(text2)
        cache = [ [-1] * n2 for i in range(n1)]

        def dfs(i, j):
            if i == n1 or j == n2:
                return 0
            if cache[i][j] != -1:
                return cache[i][j]

            if text1[i] == text2[j]:
                cache[i][j] = 1 + dfs(i + 1, j + 1)
            else:
                cache[i][j] = max(dfs(i, j +1), dfs(i + 1, j))
            return cache[i][j]

        return dfs(0, 0)

# abc dbac 
# max([bc - dbac] , [abc, bac])
#
#
#
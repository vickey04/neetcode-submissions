# Depth First Search
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjDict = defaultdict(list)

        for u, v, w in times:
            adjDict[u].append((v, w))

        minTimes = { node : float("Inf") for node in range(1, n + 1) }

        def dfs(node, times):
            if minTimes[node] < times:
                return
            
            minTimes[node] = times

            for v, w in adjDict[node]:
                dfs(v, times + w)
        
        dfs(k, 0)

        res = max(minTimes.values())

        return res if res < float("Inf") else -1

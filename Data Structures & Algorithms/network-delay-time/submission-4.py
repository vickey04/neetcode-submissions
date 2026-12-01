# Bellman Ford Algorithm
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        minTimes = { node : float("Inf") for node in range(1, n + 1) } 
        minTimes[k] = 0
        
        for i in range(n - 1):
            for v1, v2, time in times:
                if minTimes[v1] + time < minTimes[v2]:
                    minTimes[v2] = minTimes[v1] + time
        
        res = max(minTimes.values())
        return res if res < float("Inf") else -1


       
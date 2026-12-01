# Breadth First Search
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjDict = defaultdict(list)

        for u, v, w in times:
            adjDict[u].append((v, w))

        minTimes = { node : float("Inf") for node in range(1, n + 1) }
    
        queue = deque()
        queue.append((k, 0))
        minTimes[k] = 0

        while queue:
            v, w = queue.popleft()
            if minTimes[v] < w:
                continue
            for neighbour, times in adjDict[v]:
                if w + times < minTimes[neighbour]:
                    minTimes[neighbour] = w + times
                    queue.append((neighbour, w + times))

        res = max(minTimes.values())
        return res if res < float("Inf") else -1

import heapq
# Dijkstra Algorithm
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjDict = defaultdict(list)

        for u, v, w in times:
            adjDict[u].append((v, w))

        minHeap = []
        minHeap.append((0, k))
        visited = set()
        minTime = 0
        while minHeap:
            times, node = heapq.heappop(minHeap)
            if node in visited:
                continue
            minTime = times
            visited.add(node)
            for neighbour, t in adjDict[node]:
                if neighbour not in visited:
                    heapq.heappush(minHeap, (times + t, neighbour))

        return minTime if len(visited) == n else -1

       
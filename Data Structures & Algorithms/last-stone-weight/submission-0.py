import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        newstones = [ -i for i in stones ]
        heapq.heapify(newstones)

        while len(newstones) > 1:
            first = heapq.heappop(newstones)
            second = heapq.heappop(newstones)
            weight = abs(first - second)
            if weight > 0:
                heapq.heappush(newstones, -1 * weight)
            
        return abs(newstones[0]) if len(newstones) == 1 else 0 
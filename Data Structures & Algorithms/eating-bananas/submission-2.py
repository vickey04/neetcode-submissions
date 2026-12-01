import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        maxK = max(piles)
        left = 1
        right = maxK
        minRate = maxK

        while left <= right:
            mid = left + (right - left) // 2

            hours = 0
            for pile in piles:
                hours += math.ceil(pile/mid)
                if hours > h:
                    left = mid + 1
                    break
            if hours <= h:
                minRate = mid
                right = mid - 1

        return minRate
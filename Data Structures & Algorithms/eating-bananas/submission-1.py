import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        maxK = max(piles)
        left = 1
        right = maxK
        minRate = maxK

        while left <= right:
            mid = left + (right - left) // 2
            print(f'left: {left}, right: {right}, mid: {mid}')

            hours = 0
            for pile in piles:
                hours += math.ceil(pile/mid)
                print(f'mid: {mid}, hours: {hours}')
                if hours > h:
                    print(f'Hours exceeded: ({hours}). Breaking for mid: {mid}')
                    left = mid + 1
                    break
            if hours <= h:
                minRate = mid
                right = mid - 1

        return minRate
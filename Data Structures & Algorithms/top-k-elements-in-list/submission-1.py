import heapq

# Bucket Sort
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}
        n = len(nums)
        bucket = [ [] for _ in range(n + 1)]
        
        for num in nums:
            freqMap[num] = freqMap.get(num, 0) + 1

        for num, freq in freqMap.items():
            bucket[freq].append(num)

        res = []
        for i in range(n, 0, -1):
            for num in bucket[i]:
                res.append(num)
                if len(res) == k:
                    return res


class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        n = len(intervals)
        newStart, newEnd = newInterval[0], newInterval[1]
        for i in range(n):
            currentInterval = intervals[i]
            start, end = currentInterval[0], currentInterval[1]
            if newEnd < start:
                res.append([newStart, newEnd])
                return res + intervals[i:]
            if newStart <= end:
                newStart = min(start, newStart)
                newEnd = max(end, newEnd)
            else:
                res.append([start, end])

        res.append([newStart, newEnd])
        return res



            
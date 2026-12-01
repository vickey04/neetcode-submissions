class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda num: num[0])

        start = intervals[0][0]
        end = intervals[0][1]
        mergedIntervals = []

        for interval in intervals:
            if interval[0] <= end:
                end = max(interval[1], end)
            else:
                mergedIntervals.append([start, end])
                start = interval[0]
                end = interval[1]

        mergedIntervals.append([start, end])

        return mergedIntervals
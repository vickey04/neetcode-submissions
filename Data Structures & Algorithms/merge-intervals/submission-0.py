class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda num: num[0])

        mergedIntervals = [intervals[0]]

        for interval in intervals:
            end = mergedIntervals[-1][1]

            if interval[0] <= end:
                mergedIntervals[-1][1] = max(end, interval[1])
            else:
                mergedIntervals.append(interval)

        return mergedIntervals
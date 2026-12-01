class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        lineMap = defaultdict(int)
        for start, end in intervals:
            lineMap[start] += 1
            lineMap[end] -=1
        
        mergedIntervals = []
        interval = []
        intervalFound = 0
        for i in sorted(lineMap):
            if not interval:
                interval.append(i)   
            intervalFound += lineMap[i]
            if intervalFound == 0:
                interval.append(i)
                mergedIntervals.append(interval)
                interval = []
        
        return mergedIntervals



class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        if t == "" or len(t) > len(s):
            return ""
        
        freqMap = {}
        currFreqMap = {}

        for chr in t:
            freqMap[chr] = 1 + freqMap.get(chr, 0)
        
        left = 0
        targetCount = len(freqMap)
        currCount = 0
        minStrLen = float("Infinity")
        minStrIdx = [0, 0]
        for right in range(len(s)):
            chr = s[right]
            currFreqMap[chr] = 1 + currFreqMap.get(chr, 0)
            
            if chr in freqMap and currFreqMap[chr] == freqMap[chr]:
                currCount += 1
            
            while currCount == targetCount:
                if (right - left + 1) < minStrLen:
                    minStrLen = right - left + 1
                    minStrIdx = [left, right]
                
                lchr = s[left]
                currFreqMap[lchr] -= 1
                if lchr in freqMap and currFreqMap[lchr] < freqMap[lchr]:
                    currCount -= 1
                left += 1

        
        left, right = minStrIdx
        return s[left : right + 1] if minStrLen != float("Infinity") else ""
            

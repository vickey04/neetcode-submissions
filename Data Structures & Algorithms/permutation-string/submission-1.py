class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if not s1 or not s2:
            return False
        if s1 == "" and s2:
            return True

        freqMap = {}
        for letter in s1:
            freqMap[letter] = 1 + freqMap.get(letter, 0)

        left = 0
        totalLetters = len(s1)
        currCount = 0
        currMap = {}
        
        for right in range(len(s2)):
            rchr = s2[right]
            currMap[rchr] = 1 + currMap.get(rchr, 0)
            currCount += 1

            while currMap.get(rchr, 0) > freqMap.get(rchr, 0):
                lchr = s2[left]
                currMap[lchr] -= 1
                currCount -= 1
                left += 1

            if currCount == totalLetters:
                return True
        return False





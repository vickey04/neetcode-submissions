class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freqMap = {}
        left = 0
        maxFreq = 0
        res = 0

        for right in range(len(s)):
            freqMap[s[right]] = 1 + freqMap.get(s[right], 0)
            maxFreq = max(maxFreq, freqMap[s[right]])

            while (right - left + 1) - maxFreq > k:
                freqMap[s[left]] -= 1
                left += 1
            res = max(res, right - left + 1)
        return res

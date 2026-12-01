# Sliding  Window with Set
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        collected = set()
        res = 0

        for r in range(len(s)):
            while s[r] in collected:
                    collected.remove(s[l])
                    l += 1
            collected.add(s[r])
            res = max(res, r - l + 1)
        
        return res
         
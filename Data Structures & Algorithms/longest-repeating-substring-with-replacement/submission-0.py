class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charCount = {}
        res = 0

        l = 0
        maxf = 0
        for r in range(len(s)):
            charCount[s[r]] = 1 + charCount.get(s[r], 0)
            maxf = max(maxf, charCount[s[r]])

            while (r - l + 1) - maxf > k:
                charCount[s[l]] -= 1
                l += 1

            res = max(res, r - l + 1)

        return res
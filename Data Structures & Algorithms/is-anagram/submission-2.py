class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countMap1 = {}
        countMap2 = {}
        for char in s:
            if char in countMap1:
                countMap1[char] = countMap1[char] + 1
            else:
                countMap1[char] = 1

        for char in t:
            if char in countMap2:
                countMap2[char] = countMap2[char] + 1
            else:
                countMap2[char] = 1

        if len(countMap1) != len(countMap2):
            return False

        for key, val in countMap1.items():
            if key not in countMap2 or val != countMap2[key]:
                return False
        return True
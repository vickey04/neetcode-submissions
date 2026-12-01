from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramDict = defaultdict(list)

        for word in strs:
            frequencyList = [0] * 26
            for char in word:
                frequencyList[ord(char) - ord('a')] += 1 
            anagramDict[tuple(frequencyList)].append(word)
        return list(anagramDict.values())
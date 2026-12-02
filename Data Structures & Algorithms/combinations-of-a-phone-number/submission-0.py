class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        path = []
        dmap = {
            "2" : "abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz"
        }

        if not digits:
            return []

        def backtrack(start):
            if len(path) == len(digits):
                res.append("".join(path.copy()))
                return
            
            for i in range(start, len(digits)):
                digit = digits[i]
                letters = dmap[digit]
                for l in letters:
                    path.append(l)
                    backtrack(i + 1)
                    path.pop()
        
        backtrack(0)
        return res

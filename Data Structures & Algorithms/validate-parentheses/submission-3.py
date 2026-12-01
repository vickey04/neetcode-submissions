class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        bracketsDict = {')' : '(', '}' : '{', ']' : '['}
        for char in s:
            if char in bracketsDict:
                if stack and stack[-1] == bracketsDict[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        return not stack
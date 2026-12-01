class Solution:
     def isValid(self, s: str) -> bool:
        stack = []
        bracketsDict = {'(' : ')', '{' : '}', '[' : ']'}
        for char in s:
            if char in bracketsDict:
                stack.append(char)
                print(f'stack : {stack}')
            else:
                if not stack or bracketsDict[stack[-1]] != char:
                    return False
                else:
                    stack.pop()
        return not stack
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = "+-*/"

        def dfs():
            token = tokens.pop()

            if token not in operators:
                return int(token)

            right = dfs()
            left = dfs()

            if token == "+":
                return left + right
            if token == "-":
                return left - right
            if token == "*":
                return left * right
            if token == "/":
                return int(left / right)

        return dfs()



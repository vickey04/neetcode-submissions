class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = "+-*/"
        stack = []

        def evaluate(left, right, operator):
            if operator == "+":
                return left + right
            if operator == "-":
                return right - left
            if operator == "*":
                return left * right
            if operator == "/":
                return int(float (right)/ left)

        for token in tokens:
            if token in operators:
                res = evaluate(stack.pop(), stack.pop(), token)
                stack.append(res)
            else:
                stack.append(int(token))
        
        return stack.pop()

        



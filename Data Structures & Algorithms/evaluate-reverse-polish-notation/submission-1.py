class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ['+', '-', '*', '/']
        for token in tokens:
            if token in operators:
                num2 = int(stack.pop())
                num1 = int(stack.pop())
                if token == operators[0]:
                    stack.append(str(num1 + num2))
                elif token == operators[1]:
                    stack.append(str(num1 - num2))
                if token == operators[2]:
                    stack.append(str(num1 * num2))
                if token == operators[3]:
                    stack.append(str(num1 // num2))
            else:
                stack.append(token)
        
        return int(stack[0])
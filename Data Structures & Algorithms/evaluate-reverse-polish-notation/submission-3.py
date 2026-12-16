class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ['+', '-', '*', '/']
        stack = []

        for i in range(len(tokens)):
            if tokens[i] not in operators: 
                stack.append(tokens[i])
            else: 
                v1 = int(stack.pop())
                v2 = int(stack.pop())
                if tokens[i] == operators[0]:
                    stack.append(v1 + v2)
                elif tokens[i] == operators[1]:
                    stack.append(v2 - v1)
                elif tokens[i] == operators[2]:
                    stack.append(v1 * v2)
                elif tokens[i] == operators[3]: 
                    stack.append(v2 / v1)
        
        return int(stack.pop())
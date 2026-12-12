class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res = 0
        stack = []
        n = len(tokens)
        for i in range(n):
            if tokens[i] in '+-*/':
                if tokens[i] == '+':
                    b = stack.pop()
                    a = stack.pop()
                    res = a + b
                    stack.append(res)
                elif tokens[i] == '-':
                    b = stack.pop()
                    a = stack.pop()
                    res = a - b
                    stack.append(res)
                elif tokens[i] == '/':
                    b = stack.pop()
                    a = stack.pop()
                    res = int(a / b)
                    stack.append(res)
                elif tokens[i] == '*':
                    b = stack.pop()
                    a = stack.pop()
                    res = a * b
                    stack.append(res)
            else:
                stack.append(int(tokens[i]))
        return stack[0]


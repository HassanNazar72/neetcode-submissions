class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        import operator

        ops = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': lambda a, b: int(a / b),  # truncates toward zero
        }
        
        stack = []
        
        for token in tokens:
            if token in ops:
                b = stack.pop()  # top of stack
                a = stack.pop()  # one below top
                stack.append(ops[token](a, b))
            else:
                stack.append(int(token))
        
        return stack[0]
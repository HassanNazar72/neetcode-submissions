class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for i, n in enumerate(s):
            if stack and stack[-1]==n:
                stack.pop()
            else:
                stack.append(n)
        return "".join(stack)
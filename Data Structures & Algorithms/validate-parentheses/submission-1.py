class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        chopen = ['(', '[', '{', ]
        chclose = [')', ']', '}', ]
        for char in range(len(s)):
            if s[char] in chopen:
                stack.append(s[char])
            elif stack and (chopen.index(stack[-1]) == chclose.index(s[char])):
                stack.pop()
            else:
                return False
        return len(stack) == 0
            


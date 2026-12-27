class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeHash = {")": "(", "}": "{", "]": "["}

        for c in s:
            if c in closeHash:
                if stack and stack[-1]==closeHash[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False
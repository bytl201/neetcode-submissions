class Solution:
    def isValid(self, s: str) -> bool:
        char = {')': '(', '}': '{', ']': '['}
        stack = []

        for i in s:
            if i not in char:
                stack.append(i)
            else:
                if stack and stack[-1] == char[i]:
                    stack.pop()
                else:
                    return False
        return len(stack) == 0
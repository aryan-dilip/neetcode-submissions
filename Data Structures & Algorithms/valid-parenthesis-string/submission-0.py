class Solution:
    def checkValidString(self, s: str) -> bool:
        stack = [] # stores the index of (
        stars = [] # stores the index of i

        for i, ch in enumerate(s):
            if ch == '(':
                stack.append(i)
            elif ch == '*':
                stars.append(i)
            else:
                if not stack and not stars:
                    return False
                if stack:
                    stack.pop()
                else:
                    stars.pop()
        
        while stack and stars:
            if stack.pop() > stars.pop():
                return False
        
        return not stack
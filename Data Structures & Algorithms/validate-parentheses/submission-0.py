class Solution:
    def isValid(self, s: str) -> bool:
        def _is_open_paren(ch: str) -> bool:
            return ch in ('{', '[', '(')

        def _is_closing_paren(ch: str) -> bool:
            return ch in ('}', ']', ')')

        def _same_type_paren(opening_paren: str, closing_paren: str) -> bool:
            if opening_paren == '{' and closing_paren == '}':
                return True
            elif opening_paren == '[' and closing_paren == ']':
                return True
            elif opening_paren == '(' and closing_paren == ')':
                return True

            return False

        stack = []
        size = len(s)

        for i in range(size):
            ch = s[i]
            if _is_open_paren(ch):
                stack.append(ch)

            if _is_closing_paren(ch):
                if len(stack) == 0:
                    return False
                    
                last_paren = stack.pop()
                if not _same_type_paren(last_paren, ch):
                    return False

        
        return len(stack) == 0

        
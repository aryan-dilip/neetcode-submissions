class Solution:
    def checkValidString(self, s: str) -> bool:
        opens = []
        stars = []

        for i, ch in enumerate(s):
            if ch == '(':
                opens.append(i)
            elif ch == '*':
                stars.append(i)
            else:
                if not opens and not stars:
                    return False

                if opens:
                    # try to find an open brace in opens
                    opens.pop()
                else:
                    # if not present, try to find a star
                    stars.pop()

        # if any open braces are left
        # try to match them with stars of index > opens's index
        while opens:
            last_open = opens.pop()
            last_star = stars.pop() if stars else -1
            if last_open > last_star:
                return False

        return True
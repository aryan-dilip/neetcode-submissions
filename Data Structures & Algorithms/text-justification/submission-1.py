class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        res = [] # stores the justified lines
        line, length = [], 0 # stores the words per line, length doesn't contain spaces

        def justify_line(last_line=False):
            """ Helper method that justify one line """

            # Case I: Left Justified - Last line or only one word in line
            if last_line or len(line) == 1:
                res = " ".join(line) # this handles case when we have multiple words in a line
                line_length = len(res)
                remaining_spaces = maxWidth - line_length
                res += " " * remaining_spaces

                return res

            # Case II: Full Justified - multiple words in line
            gaps = len(line) - 1
            spaces_required = maxWidth - length

            spaces_in_between = spaces_required // gaps
            remaining_spaces = spaces_required % gaps

            # for each line, add the necessary spaces + one space from remaining spaces
            for i in range(gaps):
                line[i] += " " * spaces_in_between
                if remaining_spaces > 0:
                    line[i] += " "
                    remaining_spaces -= 1

            return "".join(line)


        for word in words:
            # is adding current word exceeds the allowed width?
            # line_length -> length of words + spaces needed in between words
            line_length = length + (len(line) - 1)
            if line_length + len(word) + 1 > maxWidth: # the +1 is for the extra space needed for that word
                # justify the existing line and add it to res
                res.append(justify_line())
                # reset line and length for next line
                line, length = [], 0

            # if not, add the word to the current line and update length
            line.append(word)
            length += len(word)
        
        # handle the last line
        res.append(justify_line(last_line=True))

        return res
class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        res = [] # contains justified strings
        line, length = [], 0 # line contains the number of words, length -> number of chars - spaces

        def justify_line(last_line=False):
            # Case 1: Last Line or only one word in line (left justified)
            if last_line or len(line) == 1:
                # we add all spaces to the right of the word
                curr_length = length + (len(line) - 1)
                remaining_spaces = maxWidth - curr_length

                # add space if more than one word
                res = " ".join(line)
                # add the remaining spaces in the end
                res += " " * remaining_spaces

                return res

            # Case 2: multiple words
            # line: ["foo", "bar", "goo"]
            gaps = len(line) - 1
            total_spaces = maxWidth - length

            spaces_in_between = total_spaces // gaps
            remaining_spaces = total_spaces % gaps

            for i in range(gaps):
                line[i] += " " * spaces_in_between
                if remaining_spaces > 0:
                    line[i] += " "
                    remaining_spaces -= 1

            return "".join(line)
            


        for word in words:
            # will the line be full if we add the current word
            # current length -> length of all words for spaces required
            curr_length = length + (len(line) - 1)
            if curr_length + len(word) + 1 > maxWidth: # the 1 is for additional space required for that word
                # justify the current line and add it to the res
                justified_line = justify_line()

                res.append(justified_line)
                # reset the line and length for next line
                line, length = [], 0

            # if not, then add the current word in the line
            line.append(word)
            length += len(word)


        # handle last line
        res.append(justify_line(last_line=True))

        return res
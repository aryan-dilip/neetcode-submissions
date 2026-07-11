import math

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""

        count_t, count_w = {}, {}
        for c in t:
            count_t[c] = 1 + count_t.get(c, 0)
            count_w[c] = 0

        have, need = 0, len(count_t)
        res, res_len = [-1, -1], math.inf

        left = 0
        for right in range(len(s)):
            ch = s[right]

            if ch in count_t:
                count_w[ch] += 1
                if count_w[ch] == count_t[ch]:
                    have += 1

            while have == need:
                # update res
                if (right - left + 1) < res_len:
                    res = [left, right]
                    res_len = right - left + 1

                # we need to move left forward
                ch = s[left]
                if ch in count_t:
                    count_w[ch] -= 1
                    if count_w[ch] < count_t[ch]:
                        have -= 1
                left += 1

        left, right = res
        return s[left: right + 1] if res_len != math.inf else ""
        
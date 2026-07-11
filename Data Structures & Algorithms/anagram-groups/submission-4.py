from collections import Counter, defaultdict
from typing import List
import unittest


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) # key will be tuple

        def _create_tuple(elem: str) -> tuple:
            lst = [0] * 26
            for ch in elem:
                lst[ord(ch) - ord('a')] += 1
            return tuple(lst)

        for elem in strs: # O(m) or O(26) | O(m) or O(26)
            counts = _create_tuple(elem)
            res[counts].append(elem)

        return list(res.values()) # O(n)


class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        strs = ["act","pots","tops","cat","stop","hat"]
        exp = [["hat"],["act", "cat"],["stop", "pots", "tops"]]
        exp = [sorted(elems) for elems in exp]
        res = [sorted(elems) for elems in s.groupAnagrams(strs)]
        self.assertCountEqual(exp, res)

        strs = ["x"]
        exp = [["x"]]
        exp = [sorted(elems) for elems in exp]
        res = [sorted(elems) for elems in s.groupAnagrams(strs)]
        self.assertCountEqual(exp, res)

        strs = [""]
        exp = [[""]]
        exp = [sorted(elems) for elems in exp]
        res = [sorted(elems) for elems in s.groupAnagrams(strs)]
        self.assertCountEqual(exp, res)


import unittest
from typing import List


class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded = ""

        for elem in strs:
            encoded += f"{len(elem)}#{elem}"

        return encoded

    def decode(self, s: str) -> List[str]:
        res = []
        size = len(s)
        i = 0

        while i < size:
            # iterate through i to detemine the number of chars
            chars = ""
            while s[i] != '#':
                chars += s[i]
                i += 1
            # iterate i for #
            i += 1

            res.append(s[i:i+int(chars)])

            i += int(chars)

        return res

            
class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()
        encoded = s.encode(['Hello', 'World'])
        self.assertEqual("5#Hello5#World", encoded)
        decoded = s.decode(encoded)
        self.assertEqual(["Hello", "World"], decoded)

        encoded = s.encode([''])
        self.assertEqual("0#", encoded)
        decoded = s.decode(encoded)
        self.assertEqual([""], decoded)
    
    def test_empty(self):
        s = Solution()
        encoded = s.encode([])
        self.assertEqual("", encoded)
        decoded = s.decode(encoded)
        self.assertEqual([], decoded)


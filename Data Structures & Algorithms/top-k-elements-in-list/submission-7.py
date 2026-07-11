import unittest
from collections import Counter
from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        counts = Counter(nums)
        buckets = [[] for _ in range(n + 1)]

        for key, freq in counts.items():
            buckets[freq].append(key)

        res = []
        for i in range(n, 0, -1):
            if k <= 0:
                break
            res.extend(buckets[i])
            k -= len(buckets[i])

        return res


class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        self.assertCountEqual([2, 3], s.topKFrequent([1, 2, 2, 3, 3, 3], 2))
        self.assertCountEqual([7], s.topKFrequent([7, 7], 1))

    def test_failed(self):
        s = Solution()

        self.assertCountEqual([1], s.topKFrequent([1], 1))
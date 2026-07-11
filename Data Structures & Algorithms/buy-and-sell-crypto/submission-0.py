import unittest
from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price, profit = prices[0], 0

        for i in range(1, len(prices)):
            profit = max(profit, prices[i] - min_price)
            min_price = min(min_price, prices[i])

        return profit


class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        self.assertEqual(6, s.maxProfit([10, 1, 5, 6, 7, 1]))
        self.assertEqual(0, s.maxProfit([10, 8, 7, 5, 2]))

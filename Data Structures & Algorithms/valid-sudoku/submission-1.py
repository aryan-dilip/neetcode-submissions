import unittest
from typing import List


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            vals = set()
            for j in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] in vals:
                    return False
                vals.add(board[i][j])

        for j in range(9):
            vals = set()
            for i in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] in vals:
                    return False
                vals.add(board[i][j])

        for row in range(3):
            for col in range(3):
                vals = set()
                for i in range(3):
                    for j in range(3):
                        ri = 3 * row + i
                        ci = 3 * col + j
                        if board[ri][ci] == ".":
                            continue
                        if board[ri][ci] in vals:
                            return False
                        vals.add(board[ri][ci])

        return True


class Test(unittest.TestCase):
    def test_given(self):
        s = Solution()

        board = [
            ["1", "2", ".", ".", "3", ".", ".", ".", "."],
            ["4", ".", ".", "5", ".", ".", ".", ".", "."],
            [".", "9", "8", ".", ".", ".", ".", ".", "3"],
            ["5", ".", ".", ".", "6", ".", ".", ".", "4"],
            [".", ".", ".", "8", ".", "3", ".", ".", "5"],
            ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
            [".", ".", ".", ".", ".", ".", "2", ".", "."],
            [".", ".", ".", "4", "1", "9", ".", ".", "8"],
            [".", ".", ".", ".", "8", ".", ".", "7", "9"],
        ]
        self.assertTrue(s.isValidSudoku(board))

        board = [
            ["1", "2", ".", ".", "3", ".", ".", ".", "."],
            ["4", ".", ".", "5", ".", ".", ".", ".", "."],
            [".", "9", "1", ".", ".", ".", ".", ".", "3"],
            ["5", ".", ".", ".", "6", ".", ".", ".", "4"],
            [".", ".", ".", "8", ".", "3", ".", ".", "5"],
            ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
            [".", ".", ".", ".", ".", ".", "2", ".", "."],
            [".", ".", ".", "4", "1", "9", ".", ".", "8"],
            [".", ".", ".", ".", "8", ".", ".", "7", "9"],
        ]
        self.assertFalse(s.isValidSudoku(board))


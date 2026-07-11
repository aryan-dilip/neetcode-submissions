from collections import defaultdict


class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        """
        Analysis:
            Time Complexity: O(9^2) -> O(81)
            Space Complexity: O(9^2) -> O(81)
        """
        rows = defaultdict(set) # row -> set
        cols = defaultdict(set) # col -> set
        squares = defaultdict(set) # (row // 3, col // 3) -> set

        for row in range(9):
            for col in range(9):
                val = board[row][col]

                # skip of val is empty
                if val == ".":
                    continue

                # check if already exists in sets
                if (val in rows[row] or
                    val in cols[col] or
                    val in squares[(row // 3, col // 3)]):
                    return False
                
                rows[row].add(val)
                cols[col].add(val)
                squares[(row // 3, col // 3)].add(val)

        return True
                
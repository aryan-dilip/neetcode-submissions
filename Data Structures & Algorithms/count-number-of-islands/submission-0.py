from typing import List, Set


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visit = set()
        islands = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == '1' and not (r, c) in visit:
                    islands += 1
                    self._mark_as_visited(grid, r, c, visit)
        return islands
    
    def _mark_as_visited(
        self, grid: List[List[str]], r: int, c: int, visit: Set[tuple[int, int]]
    ) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        if min(r, c) < 0 or r == ROWS or c == COLS or grid[r][c] == '0' or (r, c) in visit:
            return
        visit.add((r, c))
        self._mark_as_visited(grid, r + 1, c, visit)
        self._mark_as_visited(grid, r - 1, c, visit)
        self._mark_as_visited(grid, r, c + 1, visit)
        self._mark_as_visited(grid, r, c - 1, visit)

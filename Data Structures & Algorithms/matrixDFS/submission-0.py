class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        return self._dfs(grid, 0, 0, set())

    def _dfs(self, grid: List[List[int]], r: int, c: int, visit: Set[tuple[int, int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        # Base Case
        if min(r, c) < 0 or r >= ROWS or c >= COLS \
            or grid[r][c] == 1 or (r, c) in visit:
            # cannot proceed and find path
            return 0
        if r == ROWS - 1 and c == COLS - 1:
            return 1

        visit.add((r, c))
        count = 0
        count += self._dfs(grid, r + 1, c, visit)
        count += self._dfs(grid, r - 1, c, visit)
        count += self._dfs(grid, r, c + 1, visit)
        count += self._dfs(grid, r, c - 1, visit)

        visit.remove((r, c))
        return count

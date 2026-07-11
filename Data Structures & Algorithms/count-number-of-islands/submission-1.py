class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        num_islands = 0

        def mark_as_visited(row: int, col: int):
            # handle edge case
            if not row in range(ROWS) or \
                not col in range(COLS) or \
                (row, col) in visited or \
                grid[row][col] == '0':
                return
            
            # visit this node
            visited.add((row, col))

            # visit the neighbors
            mark_as_visited(row + 1, col)
            mark_as_visited(row - 1, col)
            mark_as_visited(row, col + 1)
            mark_as_visited(row, col - 1)

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == '1' and (r, c) not in visited:
                    # island found
                    num_islands += 1
                    mark_as_visited(r, c)

        return num_islands
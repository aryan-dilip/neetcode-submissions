class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        # Objective: Find shortest path from left most point to right most point
        # We are allowed to go diagonally
        # This will be efficiently solved using BFS
        ROWS, COLS = len(grid), len(grid[0])
        if min(ROWS, COLS) == 0:
            return -1
        if grid[0][0] == 1 or grid[ROWS-1][COLS-1] == 1:
            return -1

        queue = deque()
        visit = set()
        length = 1
        queue.append((0, 0))
        visit.add((0, 0))

        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                if r == ROWS - 1 and c == COLS - 1:
                    return length

                neighbors = [[1, 0], [-1, 0], [0, 1], [0, -1], [-1, -1], [1, 1], [1, -1], [-1, 1]]
                for nr, nc in neighbors:
                    row, col = r + nr, c + nc
                    if row not in range(ROWS) or col not in range(COLS) or \
                        grid[row][col] == 1 or (row, col) in visit:
                        continue
                    queue.append((row, col))
                    visit.add((row, col))
            length += 1
        return -1

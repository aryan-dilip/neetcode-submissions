class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # This is similar to num islands but instead
        # we need to count number of 1's in an island and return the maximum
        ROWS, COLS = len(grid), len(grid[0])
        if min(ROWS, COLS) == 0:
            return 0
        max_area = 0
        visit = set()

        def bfs(r, c) -> int:
            queue = deque()
            visit.add((r, c))
            queue.append((r, c))
            area = 1
            while queue:
                row, col = queue.popleft()
                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
                for dr, dc in directions:
                    r = row + dr
                    c = col + dc
                    if (
                        r in range(ROWS)
                        and c in range(COLS)
                        and grid[r][c] == 1
                        and (r, c) not in visit
                    ):
                        area += 1
                        queue.append((r, c))
                        visit.add((r, c))
            return area

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r, c) not in visit:
                    # we got an island, we need to
                    # start calculating the area
                    area = bfs(r, c)
                    if area > max_area:
                        max_area = area
        return max_area

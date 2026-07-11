class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        # 1. Setup
        visit = set()
        directions = [ # 4 directions we are allowed to traverse
            [1, 0], [-1, 0],
            [0, 1], [0, -1]
        ]

        # 2. Create a helper method that will track the area for an island
        # 4 options to go through and its child, max_height -> O(R * C) -> 4 ^ (R * C)
        def area(row: int, col: int) -> int: 
            """ Returns the area for an island """
            # base case
            if (row not in range(ROWS) or col not in range(COLS) or
                grid[row][col] == 0 or (row, col) in visit):
                return 0

            # mark the current as visited
            visit.add((row, col))

            # go through all directions and compute the area
            island_area = 0
            for dr, dc in directions:
                island_area += area(row + dr, col + dc)

            return 1 + island_area

        # 3. Iterate through the grid and compute the maximum area for the islands
        max_area = 0
        # traversing: O(R * C), visiting is dfs: O(4^(R * C)) -> Final: O(RC 4^(RC))
        # Space Complexity: O(RC) for set and O(RC) for recursion track -> O(RC)
        for row in range(ROWS): # O(R)  
            for col in range(COLS): # O(C)
                # early checks
                if grid[row][col] == 0 or (row, col) in visit:
                    continue

                if grid[row][col] == 1:
                    max_area = max(max_area, area(row, col))

        return max_area

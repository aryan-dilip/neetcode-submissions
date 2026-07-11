class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # Objective: We need to determine the time where all fruits rot
        # In order to do that, a fruit must be directly/indirectly 
        # connected to a rotten fruit
        # We first iterate through the matrix, 
        # calculating the fruits and rotten fruits (we'll keep a queue for rotten)
        ROWS, COLS = len(grid), len(grid[0])
        queue = deque()
        num_fruits = 0
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        
        for r in range(ROWS):
            for c in range(COLS):
                elem = grid[r][c]
                if elem == 1:
                    num_fruits += 1
                elif elem == 2:
                    queue.append((r, c))
        # num_fruits = 5, queue = [(2, 2)]
        # we don't need to keep track on visits as we can mark fruit as 2
        if num_fruits == 0:
            return 0
        
        time = -1
        while queue:
            # queue = [], time = 5
            for _ in range(len(queue)):
                row, col = queue.popleft() # 0, 1
                for dr, dc in directions:
                    r, c = row + dr, col + dc # 0, 0
                    if r not in range(ROWS) or c not in range(COLS) \
                        or grid[r][c] == 0 or grid[r][c] == 2:
                        continue
                    # We have a fresh fruit and it is next to rotten fruit
                    # make it rotten and increase time
                    grid[r][c] = 2
                    num_fruits -= 1
                    queue.append((r, c))
            time += 1
        return -1 if num_fruits != 0 else time

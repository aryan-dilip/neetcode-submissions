import heapq


class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        N = len(grid)
        visit = set()
        min_heap = [(grid[0][0], 0, 0)] # time, row, col
        visit.add((0, 0))
        directions = [[0, 1], [1, 0], [0, -1], [-1, 0]]

        while min_heap:
            time, row, col  = heapq.heappop(min_heap)
            if row == N - 1 and col == N - 1:
                return time

            for dr, dc in directions:
                nrow = row + dr
                ncol = col + dc
                if nrow not in range(N) \
                    or ncol not in range(N) \
                    or (nrow, ncol) in visit:
                    continue
                visit.add((nrow, ncol))
                heapq.heappush(min_heap, (max(time, grid[nrow][ncol]), nrow, ncol))

        return -1

"""
Time Complexity: O(n^2*log(n))
Space Complexity: stores visit and min_heap -> O(n^2)
"""
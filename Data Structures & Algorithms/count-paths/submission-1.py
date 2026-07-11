class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        paths = [0] * n
        paths[-1] = 1

        for i in range(m - 1, -1, -1):
            for j in range(n - 2, -1, -1):
                paths[j] = paths[j] + paths[j + 1]

        return paths[0]
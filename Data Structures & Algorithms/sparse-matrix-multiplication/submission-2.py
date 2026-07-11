class Solution:
    def multiply(self, mat1: List[List[int]], mat2: List[List[int]]) -> List[List[int]]:
        m, k, n = len(mat1), len(mat1[0]), len(mat2[0])

        res = [[0] * n for _ in range(m)]

        for i in range(m):
            for j in range(n):
                mul_val = 0
                for v in range(k):
                    mul_val += mat1[i][v] * mat2[v][j]
                res[i][j] = mul_val

        return res

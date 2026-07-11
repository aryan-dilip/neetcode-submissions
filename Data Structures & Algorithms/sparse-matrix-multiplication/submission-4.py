class Solution:
    def multiply(self, mat1: List[List[int]], mat2: List[List[int]]) -> List[List[int]]:
        m, k, n = len(mat1), len(mat1[0]), len(mat2[0])

        sparse_a = defaultdict(dict)
        for i in range(m):
            for t in range(k):
                if mat1[i][t] != 0:
                    sparse_a[i][t] = mat1[i][t]

        sparse_b = defaultdict(dict)
        for j in range(n):
            for t in range(k):
                if mat2[t][j] != 0:
                    sparse_b[t][j] = mat2[t][j]

        res = [[0] * n for _ in range(m)]
        for i, row_a in sparse_a.items():
            for t, val_a in row_a.items():
                for j, val_b in sparse_b[t].items():
                    res[i][j] += val_a * val_b

        return res

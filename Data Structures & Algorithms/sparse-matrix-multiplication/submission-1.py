class Solution:
    def multiply(self, mat1: List[List[int]], mat2: List[List[int]]) -> List[List[int]]:
        """"
        Analysis:
            TC: O(m * n * k)
            SC: O(m, n)
        """
        M, N = len(mat1), len(mat2[0])
        k = len(mat1[0])
        
        sparse_a = [[] for _ in range(M)]
        for i in range(M):
            for t in range(k):
                if mat1[i][t] != 0:
                    sparse_a[i].append((t, mat1[i][t]))
        
        sparse_b = [[] for _ in range(k)]
        for t in range(k):
            for j in range(N):
                if mat2[t][j] != 0:
                    sparse_b[t].append((j, mat2[t][j]))
        
        res = [[0] * N for _ in range(M)]
        for i in range(M):
            for t, va in sparse_a[i]:
                for j, vb in sparse_b[t]:
                    res[i][j] += va * vb

        return res

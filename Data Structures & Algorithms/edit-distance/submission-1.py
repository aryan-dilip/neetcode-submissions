class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        M, N = len(word1), len(word2)

        def dfs(i, j):
            if j == N:
                return M - i if i < M else 0
            if i == M:
                return N - j if j < N else 0

            if word1[i] == word2[j]:
                return dfs(i + 1, j + 1)
            else:
                return 1 + min(
                    dfs(i, j + 1), # insert
                    dfs(i + 1, j), # delete
                    dfs(i + 1, j + 1) # replace
                )

        return dfs(0, 0)